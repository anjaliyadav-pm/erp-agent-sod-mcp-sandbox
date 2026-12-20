"""Minimal runnable JSON-RPC 2.0 MCP Server with live SoD & 3-Tier Irreversibility Policy Gate."""
import json
import sys
from typing import Dict, Any, List
from policy_engine import TOOL_TIERS, evaluate_tool_call

AGENT_SUSPENDED = False


def handle_jsonrpc_request(req: Dict[str, Any], session_history: List[str]) -> Dict[str, Any]:
    global AGENT_SUSPENDED
    req_id = req.get("id", 1)
    method = req.get("method")
    params = req.get("params", {})

    if method == "tools/list":
        tools = [{"name": k, "tier": v} for k, v in TOOL_TIERS.items()]
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": tools, "agent_suspended": AGENT_SUSPENDED}}

    if method == "admin/kill_switch":
        AGENT_SUSPENDED = bool(params.get("suspend", True))
        return {"jsonrpc": "2.0", "id": req_id, "result": {"agent_suspended": AGENT_SUSPENDED}}

    if method == "tools/call":
        if AGENT_SUSPENDED:
            return {"jsonrpc": "2.0", "id": req_id, "result": {"decision": "DENY_AGENT_SUSPENDED_KILL_SWITCH"}}
        name = params.get("name", "")
        dual = bool(params.get("dual_approval", False))
        res = evaluate_tool_call(name, session_history, dual_approval=dual)
        return {"jsonrpc": "2.0", "id": req_id, "result": res}

    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Method not found: {method}"}}


if __name__ == "__main__":
    # Stdio JSON-RPC loop for real MCP client integration
    history: List[str] = []
    for line in sys.stdin:
        if not line.strip():
            continue
        resp = handle_jsonrpc_request(json.loads(line), history)
        print(json.dumps(resp), flush=True)
