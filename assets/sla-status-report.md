# SLA Status Report Template

---

## SLA Dashboard — {timestamp}

### Summary
- **Total Open Tickets:** {total}
- **On Track:** {on_track_count} ✅
- **At Risk (< 30 min remaining):** {at_risk_count} ⚠️
- **Breached:** {breached_count} 🚨

### Breached Tickets (Immediate Action Required)

| ID | Subject | SLA Type | Breached By | Assignee | Action |
|----|---------|----------|-------------|----------|--------|
| {id} | {subject} | {response/resolution} | {time_over} | {assignee} | {recommended_action} |

### At-Risk Tickets (Intervention Needed)

| ID | Subject | SLA Type | Time Remaining | Assignee |
|----|---------|----------|----------------|----------|
| {id} | {subject} | {type} | {remaining} | {assignee} |

### SLA Performance (This Period)

| Metric | Target | Actual | Status |
|--------|--------|--------|--------|
| Response SLA met | 95% | {actual}% | {status_emoji} |
| Resolution SLA met | 90% | {actual}% | {status_emoji} |
| Mean time to respond | < 15 min | {actual} min | {status_emoji} |
| Mean time to resolve | < 4 hours | {actual} hours | {status_emoji} |

---

*Generated from mcp-itsm | {timestamp}*
