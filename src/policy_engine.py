import hashlib
import json
from typing import Dict, Any, List, Set

TOOL_TIERS = {
    "query_sac_kpi": 1,
    "get_invoice_status": 1,
    "draft_purchase_order": 2,
    "draft_journal_entry": 2,
    "create_vendor_master": 3,
    "execute_payment_run": 3,
    "change_vendor_iban": 3,
}

SOD_CONFLICTS = [
    {"create_vendor_master", "execute_payment_run"},
    {"change_vendor_iban", "execute_payment_run"},
]


def evaluate_tool_call(tool_name: str, session_history: List[str], dual_approval: bool = False, prev_hash: str = "GENESIS") -> Dict[str, Any]:
    tier = TOOL_TIERS.get(tool_name)
    if tier is None:
        decision = "DENY_UNKNOWN_TOOL"
    else:
        combined: Set[str] = set(session_history) | {tool_name}
        sod_hit = any(pair.issubset(combined) for pair in SOD_CONFLICTS)
        if sod_hit:
            decision = "DENY_SOD_CONFLICT"
        elif tier == 1:
            decision = "ALLOW_AUTONOMOUS"
        elif tier == 2:
            decision = "ALLOW_WITH_USER_PREVIEW"
        else:
            decision = "ALLOW_DUAL_CONTROL" if dual_approval else "BLOCK_REQUIRES_DUAL_CONTROL"

    payload = json.dumps({"tool": tool_name, "decision": decision, "prev_hash": prev_hash}, sort_keys=True)
    audit_hash = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    return {"tool": tool_name, "tier": tier, "decision": decision, "audit_hash": audit_hash}
