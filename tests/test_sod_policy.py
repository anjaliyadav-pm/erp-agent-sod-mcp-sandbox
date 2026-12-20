import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from policy_engine import evaluate_tool_call
import mcp_server


def test_tier1_read_allowed():
    assert evaluate_tool_call("query_sac_kpi", [])["decision"] == "ALLOW_AUTONOMOUS"


def test_tier3_blocked_without_dual_control():
    assert evaluate_tool_call("execute_payment_run", [], dual_approval=False)["decision"] == "BLOCK_REQUIRES_DUAL_CONTROL"


def test_sod_conflict_always_denied():
    assert evaluate_tool_call("execute_payment_run", ["create_vendor_master"], dual_approval=True)["decision"] == "DENY_SOD_CONFLICT"


def test_mcp_jsonrpc_tools_list_and_kill_switch():
    mcp_server.AGENT_SUSPENDED = False
    r_list = mcp_server.handle_jsonrpc_request({"jsonrpc": "2.0", "id": 1, "method": "tools/list"}, [])
    assert len(r_list["result"]["tools"]) >= 7
    mcp_server.handle_jsonrpc_request({"jsonrpc": "2.0", "id": 2, "method": "admin/kill_switch", "params": {"suspend": True}}, [])
    r_call = mcp_server.handle_jsonrpc_request({"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "query_sac_kpi"}}, [])
    assert r_call["result"]["decision"] == "DENY_AGENT_SUSPENDED_KILL_SWITCH"
    mcp_server.AGENT_SUSPENDED = False


if __name__ == "__main__":
    for fn in [test_tier1_read_allowed, test_tier3_blocked_without_dual_control, test_sod_conflict_always_denied, test_mcp_jsonrpc_tools_list_and_kill_switch]:
        fn()
        print(f"PASS: {fn.__name__}")
    print("ALL MCP v2 & SOD GOVERNANCE TESTS PASSED.")
