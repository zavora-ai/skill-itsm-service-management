# ITSM Service Management Skill

> KB-first IT service management for AI agents — auto-resolve from knowledge base, triage incidents, track SLA compliance, manage change requests, and escalate intelligently across Slack, email, and push notifications.

[![Skill Standard](https://img.shields.io/badge/standard-agentskills.io-blue)](https://agentskills.io)
[![MCP Server](https://img.shields.io/badge/mcp--server-mcp--itsm-green)](https://github.com/zavora-ai/mcp-itsm)
[![ADK-Rust Enterprise](https://img.shields.io/badge/ADK--Rust-Enterprise-purple.svg)](https://enterprise.adk-rust.com)
[![License](https://img.shields.io/badge/license-Apache--2.0-orange)](LICENSE)

## What This Skill Does

This skill turns the 25-tool mcp-itsm server into an **intelligent L1/L2 support operator**. The key insight: 40%+ of IT issues can be resolved from the knowledge base without creating a ticket at all.

| Workflow | Tool Calls | What It Achieves |
|----------|-----------|------------------|
| Handle Support Request | 1 (agentic) | KB-first resolution, duplicate detection, auto-classification |
| Ticket Lifecycle | 2-3 | Triage, diagnose, advance, reassign |
| SLA Monitoring | 1-2 | Breach detection with escalation actions |
| Change Management | 2 | Risk-assessed change requests with rollback plans |
| Knowledge Search | 1 | Find and present relevant KB articles |

### Without this skill:
- Agent creates tickets for every issue (even KB-resolvable ones)
- No duplicate detection — same incident gets 5 tickets
- SLA breaches go unnoticed until too late
- Change requests lack proper risk assessment
- No cross-system escalation (Slack, email, paging)

### With this skill:
- 40%+ issues resolved from KB without ticket creation
- Automatic duplicate detection and linking
- Proactive SLA monitoring with escalation triggers
- Governed change requests with rollback plans
- Multi-channel escalation (Slack + Email + Push)

## Installation

### Claude Code
```bash
git clone https://github.com/zavora-ai/skill-itsm-service-management.git \
  ~/.skills/skills/itsm-service-management
```

### ADK-Rust
```bash
cp -r itsm-service-management /path/to/project/.skills/skills/
```

### Claude.ai
Download ZIP → Settings > Capabilities > Skills > Upload

## Requirements

**Required:**
- `mcp-itsm` server connected (v1.1.0+)

**Optional (for cross-MCP escalation):**
- `mcp-slack` — real-time incident alerts and escalation
- `mcp-email` — user acknowledgment and resolution notifications
- `mcp-notifications` — on-call paging for critical incidents
- `mcp-calendar` — change window scheduling

## Folder Structure

```
itsm-service-management/
├── SKILL.md                     # Main skill (loaded on trigger)
├── scripts/
│   └── sla_risk.py              # SLA breach risk calculator
├── assets/
│   └── sla-status-report.md     # Output template for SLA dashboards
├── references/
│   ├── tool-sequences.md        # Exact tool call patterns
│   ├── cross-mcp-workflows.md   # ITSM + Slack + Email + Notifications
│   └── examples.md              # 5 real-world scenarios with traces
├── README.md
└── LICENSE
```

## How It Works

### The KB-First Principle

```
User reports issue
    ↓
handle_support_request (single tool call)
    ├── Classifies issue (category, priority, queue)
    ├── Searches knowledge base
    │   └── Match found? → Resolve immediately (no ticket!)
    ├── Checks for duplicates
    │   └── Duplicate? → Link to existing incident
    └── No match, no duplicate → Create ticket + route
```

This means most common issues (password resets, VPN troubleshooting, software installation) get resolved in **1 tool call** without creating ticket noise.

### Priority Auto-Escalation

The ITSM server detects urgency keywords and auto-escalates:
- "outage", "all users", "production down" → **Critical**
- "data loss", "security breach" → **Critical**
- "multiple users", "department-wide" → **High**

## Example

**User:** "VPN is down for all users in the Nairobi office"

**Agent behavior:**
1. Calls `handle_support_request` with full context
2. Server detects "all users" + "down" → auto-escalates to Critical
3. Creates INC-1001, assigns to Network Team
4. Returns ticket ID and SLA targets

**Result:**
```
🚨 Critical Incident Created
Ticket: INC-1001 | Priority: Critical | Queue: Network Team
SLA: 15 min response, 1 hour resolution

Would you like me to alert #incident-response on Slack?
```

## Success Criteria

| Metric | Target |
|--------|--------|
| Trigger rate | 90% on IT support queries |
| KB resolution rate | 40%+ resolved without ticket |
| Workflow completion | 1-4 tool calls |
| Error rate | 0 failed API calls |
| SLA awareness | Always checks SLA on ticket interactions |

## MCP Server Compatibility

Designed for [mcp-itsm](https://github.com/zavora-ai/mcp-itsm) v1.1.0+:

| Feature | Supported |
|---------|:---------:|
| Agentic workflows (handle/triage/diagnose) | ✅ |
| Knowledge base (TF-IDF search) | ✅ |
| Ticket lifecycle (12 tools) | ✅ |
| Change management | ✅ |
| Duplicate detection (30% overlap) | ✅ |
| Priority auto-escalation | ✅ |

## Contributors

| [<img src="https://github.com/jkmaina.png" width="80px;" alt=""/><br /><sub><b>James Karanja Maina</b></sub>](https://github.com/jkmaina) |
|:---:|

## License

Apache-2.0

---

Part of the [ADK-Rust Enterprise](https://enterprise.adk-rust.com) skills ecosystem.

Built with ❤️ by [Zavora AI](https://zavora.ai)
