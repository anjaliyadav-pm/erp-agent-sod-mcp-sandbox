# Enterprise ERP Agent Governance, SoD & MCP Tool-Boundary Sandbox

[![MCP SoD Gate](https://github.com/anjaliyadav-pm/erp-agent-sod-mcp-sandbox/actions/workflows/mcp-sod-gate.yml/badge.svg)](https://github.com/anjaliyadav-pm/erp-agent-sod-mcp-sandbox/actions/workflows/mcp-sod-gate.yml)

Reference governance architecture for **Enterprise ERP AI Agents** combining an **A2A Agent Card**, **MCP tool-permission tiers** (Tier-1 Read-Only, Tier-2 Draft with Preview, Tier-3 Irreversible Action Gate), **Segregation of Duties (SoD)** conflict enforcement across FI/MM/SD, and a **SHA-256 hash-chained audit trail**.

🚀 **[Launch Interactive ERP Governance & SoD Simulator ↗](https://anjaliyadav-pm.github.io/erp-agent-sod-mcp-sandbox/)**

## 1. Problem & Target User
Giving an AI agent broad ERP tool access violates enterprise audit controls (SOX / ISO / EU AI Act Articles 12 & 14). Even when a user has legitimate intent, an agent must never execute conflicting SoD pairs (e.g., *Create Vendor* + *Release Payment*) without dual-control approval.

## 2. 3-Tier Irreversibility Policy
- **Tier 1 (Autonomous Read):** Analytics queries, invoice status lookup, inventory ATP checks.
- **Tier 2 (Preview & Confirm):** Draft Purchase Order, draft Journal Entry, draft customer credit memo.
- **Tier 3 (Hard Block + Dual Control):** Vendor bank-detail change, payment run execution, GL period close.

## 3. Run Locally

```bash
python3 tests/test_sod_policy.py
```

> **Disclaimer:** All repositories in this portfolio are independent personal reference labs built on personal hardware using **100% synthetic data**. Domain workflows (Enterprise ERP, Post-Trade Digital Securities, Retail WealthTech) and regulatory control mappings (EU AI Act, DORA, SoD) are educational demonstrators only and do not represent proprietary systems, formal certifications, or any current or former employer.
