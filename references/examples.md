# ITSM Skill Examples

## Example 1: "I can't connect to VPN"

**User says:** "A user reports they can't connect to VPN since this morning. Getting timeout errors."

**Skill routes to:** WORKFLOW 1 (Handle Support Request)

**Tool calls:**
```
1. handle_support_request(
     subject: "Cannot connect to VPN - timeout errors",
     description: "User reports VPN connection timeout since this morning.",
     requester: "user@company.com"
   )
   → {outcome: "resolved_with_kb", article: "VPN Troubleshooting Guide", score: 13.3}
```

**Response:**
```
✅ Resolved from Knowledge Base

**Issue:** VPN connection timeout
**Resolution:** Found matching KB article "VPN Troubleshooting Guide"

**Steps to share with user:**
1. Disconnect and reconnect VPN client
2. Clear DNS cache: `sudo dscacheutil -flushcache`
3. If persists, restart the VPN service in System Preferences
4. If still failing, check if corporate firewall is blocking port 443

No ticket created — resolved from knowledge base.
```

## Example 2: "VPN is down for the entire Nairobi office"

**User says:** "VPN is down for all users in the Nairobi office. Nobody can work."

**Skill routes to:** WORKFLOW 1 (Handle Support Request — but this will escalate)

**Tool calls:**
```
1. handle_support_request(
     subject: "VPN down for all users - Nairobi office",
     description: "Complete VPN outage affecting all users in Nairobi office. Nobody can access corporate resources. Keywords: outage, all users.",
     requester: "it-admin@company.com"
   )
   → {outcome: "ticket_created", id: "INC-1001", priority: "critical", queue: "Network Team"}
```

**Response:**
```
🚨 Critical Incident Created

**Ticket:** INC-1001
**Priority:** Critical (auto-escalated: "all users" + "outage")
**Queue:** Network Team
**SLA:** 15 min response, 1 hour resolution

The system detected this as a major incident affecting all users and auto-escalated to Critical priority.

Would you like me to:
1. Alert the #incident-response Slack channel?
2. Page the on-call network engineer?
3. Check for related incidents?
```

## Example 3: "What's the SLA status on INC-1001?"

**User says:** "Are we breaching SLA on the VPN incident?"

**Skill routes to:** WORKFLOW 3 (SLA Monitoring)

**Tool calls:**
```
1. get_sla(ticket_id: "INC-1001")
   → {
       response_sla: {target: "15min", elapsed: "12min", remaining: "3min", status: "at_risk"},
       resolution_sla: {target: "1h", elapsed: "12min", remaining: "48min", status: "ok"}
     }
```

**Response:**
```
## SLA Status: INC-1001

| SLA | Target | Elapsed | Remaining | Status |
|-----|--------|---------|-----------|--------|
| Response | 15 min | 12 min | ⚠️ 3 min | AT RISK |
| Resolution | 1 hour | 12 min | 48 min | ✅ OK |

⚠️ **Response SLA breaching in 3 minutes!**

Recommended action: Assign immediately or acknowledge the ticket to stop the response clock.

Want me to escalate to the IT manager?
```

## Example 4: "We need to upgrade the VPN firmware"

**User says:** "Based on the VPN incidents, we need to schedule a firmware upgrade for the gateway."

**Skill routes to:** WORKFLOW 4 (Change Management)

**Tool calls:**
```
1. search_tickets(query: "VPN", status: "resolved")
   → [INC-1001, INC-1005, INC-1008]

2. open_change_request(
     title: "Upgrade VPN gateway firmware to v4.2.1",
     description: "Multiple VPN timeout incidents traced to firmware bug. Upgrade resolves known issue CVE-2024-XXXX.",
     risk: "medium",
     impact: "All VPN users (200+) will experience 5-min downtime during upgrade",
     rollback_plan: "Revert to firmware v4.1.3 via console. Backup config saved to /backups/vpn-gw-20250118.tar",
     implementation_window: "Saturday 02:00-04:00 UTC",
     related_incidents: ["INC-1001", "INC-1005", "INC-1008"]
   )
   → {id: "CHG-001", status: "pending_approval"}
```

**Response:**
```
✅ Change Request Created

**ID:** CHG-001
**Title:** Upgrade VPN gateway firmware to v4.2.1
**Status:** Pending Approval
**Risk:** Medium
**Window:** Saturday 02:00-04:00 UTC
**Related Incidents:** INC-1001, INC-1005, INC-1008

The change request requires CAB approval. Linked 3 incidents as justification.

Would you like me to schedule a calendar event for the maintenance window?
```

## Example 5: "Show me all open P1 tickets"

**User says:** "What critical tickets do we have open right now?"

**Skill routes to:** WORKFLOW 2 (Ticket Lifecycle — search)

**Tool calls:**
```
1. search_tickets(priority: "critical", status: "open")
   → [{id: "INC-1001", subject: "VPN down Nairobi", assignee: "network-lead", sla: "at_risk"},
      {id: "INC-1010", subject: "Payment gateway timeout", assignee: null, sla: "breached"}]
```

**Response:**
```
## Open Critical Tickets (2)

| ID | Subject | Assignee | SLA |
|----|---------|----------|-----|
| INC-1001 | VPN down Nairobi office | network-lead | ⚠️ At Risk |
| INC-1010 | Payment gateway timeout | ❌ Unassigned | 🚨 BREACHED |

**Immediate action needed:**
- INC-1010 is unassigned AND SLA breached. Needs immediate assignment.

Want me to assign INC-1010 to the on-call engineer?
```
