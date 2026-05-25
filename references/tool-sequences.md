# ITSM Tool Sequences Reference

## Tool Inventory (mcp-itsm server, 25 tools)

### Agentic Workflows (use these first)
| Tool | Purpose | Risk |
|------|---------|------|
| `handle_support_request` | End-to-end: classify → deduplicate → KB → resolve/create | write |
| `auto_triage` | Reclassify, SLA risk check, find related incidents | write |
| `diagnose_ticket` | KB search + pattern analysis + next-action recommendation | read |

### Knowledge Base
| Tool | Purpose |
|------|---------|
| `search_knowledge` | TF-IDF scored article search |
| `create_kb_article` | Add new article |
| `update_kb_article` | Update existing |
| `delete_kb_article` | Remove article |
| `list_kb_articles` | List all/by category |

### Ticket Lifecycle
| Tool | Purpose |
|------|---------|
| `create_ticket` | Create incident/request/task |
| `get_ticket` | Full details with history |
| `search_tickets` | Search by keyword/status/assignee/queue |
| `update_ticket` | Change priority/category/service |
| `transition_ticket` | Move through workflow states |
| `assign_ticket` | Assign to user/team |
| `route_ticket` | Move to queue |
| `close_ticket` | Close with resolution |
| `get_sla` | SLA deadlines and breach state |

### Change & Catalog
| Tool | Purpose |
|------|---------|
| `open_change_request` | Open CHG with risk/impact/rollback |

## Sequence: KB-First Resolution (1 call)

The fastest path — let the server handle everything:
```
handle_support_request(
  subject: "Cannot connect to VPN",
  description: "User reports VPN timeout errors since this morning. Error: CONNECTION_TIMEOUT. Affected: user@company.com. OS: macOS 14.2",
  requester: "user@company.com"
)
→ Returns one of:
  - {outcome: "resolved_with_kb", article: "VPN Troubleshooting", score: 13.3}
  - {outcome: "linked_to_existing", ticket: "INC-1001", reason: "30% word overlap"}
  - {outcome: "ticket_created", id: "INC-1005", priority: "medium", queue: "Network Team"}
```

## Sequence: Manual Multi-Step Resolution (3-4 calls)

When you need more control:
```
1. search_knowledge(query: "VPN connection timeout macOS")
   → [{title: "VPN Troubleshooting", score: 13.3, body: "Step 1: ..."}]
   → If score > 10: Present article to user, done.

2. search_tickets(query: "VPN timeout", status: "open")
   → [{id: "INC-1001", subject: "VPN down Nairobi office", status: "in_progress"}]
   → If match: Inform user their issue is related to INC-1001

3. create_ticket(
     type: "incident",
     subject: "VPN connection timeout - user@company.com",
     description: "Full context...",
     priority: "medium",
     category: "Network"
   )
   → {id: "INC-1005"}

4. route_ticket(id: "INC-1005", queue: "Network Team")
```

## Sequence: Incident Triage (2 calls)

```
1. auto_triage(ticket_id: "INC-1005")
   → {
       reclassification: {priority: "high", category: "Network"},
       sla_risk: "at_risk",
       related_incidents: ["INC-1001"],
       recommendation: "Escalate - related to major VPN outage"
     }

2. Based on recommendation:
   - assign_ticket(id: "INC-1005", assignee: "network-lead")
   - OR route_ticket(id: "INC-1005", queue: "L2-Network")
```

## Sequence: SLA Check and Escalation (2-3 calls)

```
1. get_sla(ticket_id: "INC-1001")
   → {
       response_sla: {target: "1h", elapsed: "45min", remaining: "15min", status: "at_risk"},
       resolution_sla: {target: "4h", elapsed: "2h", remaining: "2h", status: "ok"}
     }

2. If at_risk or breached:
   assign_ticket(id: "INC-1001", assignee: "escalation-team")
   
3. Notify (cross-MCP):
   slack_send_message(channel: "#it-escalations", text: "🚨 INC-1001 response SLA breaching in 15 min")
```

## Sequence: Change Request (2 calls)

```
1. search_tickets(query: "VPN", status: "resolved", limit: 5)
   → Find related incidents that justify the change

2. open_change_request(
     title: "Upgrade VPN gateway firmware",
     description: "Multiple VPN timeout incidents (INC-1001, INC-1005). Root cause: outdated firmware.",
     risk: "medium",
     impact: "All VPN users (200+) will experience 5-min downtime",
     rollback_plan: "Revert to previous firmware image via console",
     implementation_window: "Saturday 02:00-04:00 UTC",
     related_incidents: ["INC-1001", "INC-1005"]
   )
```

## Ticket State Machine

```
New → In Progress → Pending → Resolved → Closed
         ↓              ↑
         └── Escalated ─┘
```

Valid transitions:
- New → In Progress (assigned and working)
- In Progress → Pending (waiting on user/vendor)
- Pending → In Progress (response received)
- In Progress → Resolved (fix applied)
- Resolved → Closed (user confirms or auto-close after 3 days)
- Any → Escalated (SLA breach or complexity)

## Priority Escalation Keywords

The server auto-escalates when these appear in descriptions:
- "outage", "all users", "critical system", "production down"
- "data loss", "security breach", "compliance"
- "CEO", "board", "customer-facing"

These override default classification rules and set priority to Critical.
