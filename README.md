# ERP Agent Governance, SoD & MCP Control Plane (v2.0.0)

[![MCP SoD Gate](https://github.com/anjaliyadav-pm/erp-agent-sod-mcp-sandbox/actions/workflows/mcp-sod-gate.yml/badge.svg)](https://github.com/anjaliyadav-pm/erp-agent-sod-mcp-sandbox/actions/workflows/mcp-sod-gate.yml)

Enterprise Agent Governance Control Plane featuring a **runnable JSON-RPC 2.0 MCP Server (`src/mcp_server.py`)**, an **A2A Agent Card**, **Segregation of Duties (SoD)** conflict blocking across FI/MM/SD, an **Emergency Kill-Switch**, and a **Visual Admin Policy Configurator**.

🚀 **[Launch Interactive Admin Control Plane ↗](https://anjaliyadav-pm.github.io/erp-agent-sod-mcp-sandbox/)**

## What's New in v2.0.0
- Added runnable **JSON-RPC 2.0 MCP server** (`tools/list`, `tools/call`, `admin/kill_switch`) verified in CI.
- Added **Visual Business Admin Policy Configurator** in the live UI: toggle SoD enforcement, Tier-3 dual control, or Emergency Suspension and immediately see agent decisions change.
- Clear separation between implemented protocol layer (`src/mcp_server.py`) and synthetic ERP tool stubs.

## Run Locally
```bash
python3 tests/test_sod_policy.py
```

> **Disclaimer:** All repositories in this portfolio are independent personal reference projects built on personal hardware using **100% synthetic or appropriately licensed public data**. Domain workflows (Enterprise Cloud ERP, EU Post-Trade Digital Securities, Retail WealthTech) and regulatory control mappings (EU AI Act, DORA, SoD) are educational demonstrators only and do not represent proprietary systems, formal certifications, or any current or former employer.
