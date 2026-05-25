# ITSM Cross-MCP Workflows

## ITSM + Slack: Real-time Escalation

### P1 Incident Created → Alert on-call channel
```
ITSM: handle_support_request(...) → {outcome: "ticket_created", id: "INC-1010", priority: "critical"}
SLACK: slack_send_message(
  channel: "#incident-response",
  text: "🚨 *P1 Incident Created*\n*INC-1010:* Production database unresponsive\n*Queue:* Database Team\n*SLA:* 15 min response, 1h resolution\nPlease acknowledge immediately."
)
```

### SLA Breach Imminent → Escalate
```
ITSM: get_sla(ticket_id: "INC-1010") → {response_sla: {remaining: "5min", status: "at_risk"}}
SLACK: slack_send_message(
  channel: "#it-managers",
  text: "⚠️ *SLA Breach in 5 min*\nINC-1010 has no response. Current assignee: @dbadmin. Escalating to @it-director."
)
ITSM: assign_ticket(id: "INC-1010", assignee: "it-director")
```

## ITSM + Email: User Communication

### Ticket Created → Acknowledge to user
```
ITSM: create_ticket(...) → {id: "INC-1011", requester: "user@company.com"}
EMAIL: email_send(
  to: "user@company.com",
  subject: "Your request INC-1011 has been received",
  body: "Hi, we've received your request and assigned it to our team. You can track progress by referencing INC-1011. Expected response within 1 hour."
)
```

### Ticket Resolved → Notify requester
```
ITSM: close_ticket(id: "INC-1011", resolution: "Reset network adapter resolved connectivity issue")
EMAIL: email_send(
  to: "user@company.com",
  subject: "INC-1011 Resolved: Network connectivity issue",
  body: "Your issue has been resolved. Solution: Reset network adapter. If the issue recurs, reply to this email and we'll reopen the ticket."
)
```

## ITSM + Notifications: On-Call Paging

### Critical incident outside business hours
```
ITSM: create_ticket(priority: "critical", ...) → {id: "INC-1012"}
NOTIFICATIONS: notification_send(
  recipient: on_call_engineer_id,
  channel: "push",
  title: "🚨 P1: Production Down",
  body: "INC-1012: Payment gateway timeout. All transactions failing. Acknowledge within 5 min.",
  priority: "critical"
)
```

## ITSM + Calendar: Change Window Scheduling

### Change request approved → Schedule implementation
```
ITSM: open_change_request(title: "DB migration", implementation_window: "Sat 02:00 UTC")
CALENDAR: calendar_create_event(
  title: "CHG-001: Database Migration (Maintenance Window)",
  start: "2025-02-01T02:00:00Z",
  end: "2025-02-01T04:00:00Z",
  attendees: ["dba@company.com", "oncall@company.com"],
  description: "Rollback plan: Restore from snapshot taken at 01:55 UTC"
)
```

## ITSM + Knowledge Base + CRM: Full Support Loop

### Customer reports issue → Resolve → Update CRM
```
Step 1 (ITSM): handle_support_request(subject: "Billing discrepancy", requester: "client@acme.com")
  → {outcome: "ticket_created", id: "SR-2001"}

Step 2 (ITSM): diagnose_ticket(ticket_id: "SR-2001")
  → {kb_match: "Billing FAQ: Pro-rated charges", recommendation: "Explain pro-rating"}

Step 3 (ITSM): close_ticket(id: "SR-2001", resolution: "Explained pro-rated billing for mid-cycle upgrade")

Step 4 (EMAIL): email_send(to: "client@acme.com", subject: "SR-2001 Resolved", body: "...")

Step 5 (CRM): create_activity(
  type: "note",
  subject: "Support ticket SR-2001 resolved",
  description: "Client asked about billing discrepancy. Explained pro-rating. No further action needed.",
  record_id: "contact_id_for_client"
)
```
