import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from policy_engine import evaluate_tool_call


def test_tier1_read_allowed():
    r = evaluate_tool_call("query_sac_kpi", [])
    assert r["decision"] == "ALLOW_AUTONOMOUS"


def test_tier3_blocked_without_dual_control():
    r = evaluate_tool_call("execute_payment_run", [], dual_approval=False)
    assert r["decision"] == "BLOCK_REQUIRES_DUAL_CONTROL"


def test_sod_conflict_always_denied():
    r = evaluate_tool_call("execute_payment_run", ["create_vendor_master"], dual_approval=True)
    assert r["decision"] == "DENY_SOD_CONFLICT"


def test_unknown_tool_denied():
    r = evaluate_tool_call("drop_erp_table", [])
    assert r["decision"] == "DENY_UNKNOWN_TOOL"


if __name__ == "__main__":
    for fn in [
        test_tier1_read_allowed,
        test_tier3_blocked_without_dual_control,
        test_sod_conflict_always_denied,
        test_unknown_tool_denied,
    ]:
        fn()
        print(f"PASS: {fn.__name__}")
    print("ALL MCP & SOD GOVERNANCE TESTS PASSED.")
