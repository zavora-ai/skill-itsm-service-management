#!/usr/bin/env python3
"""
SLA Breach Risk Calculator
Determines breach risk level and recommended action based on time remaining.
Usage: python sla_risk.py '{"response_remaining_min": 5, "resolution_remaining_min": 120, "priority": "critical"}'
"""
import json
import sys

# SLA targets by priority (in minutes)
SLA_TARGETS = {
    "critical": {"response": 15, "resolution": 60},
    "high": {"response": 30, "resolution": 240},
    "medium": {"response": 60, "resolution": 480},
    "low": {"response": 120, "resolution": 1440},
}

def assess_risk(data: dict) -> dict:
    priority = data.get("priority", "medium")
    response_remaining = data.get("response_remaining_min")
    resolution_remaining = data.get("resolution_remaining_min")
    targets = SLA_TARGETS.get(priority, SLA_TARGETS["medium"])

    result = {"priority": priority, "actions": []}

    # Response SLA
    if response_remaining is not None:
        if response_remaining <= 0:
            result["response_status"] = "breached"
            result["actions"].append("IMMEDIATE: Assign and acknowledge ticket NOW")
        elif response_remaining <= targets["response"] * 0.2:
            result["response_status"] = "critical"
            result["actions"].append(f"URGENT: Response SLA breaching in {response_remaining} min. Escalate to manager.")
        elif response_remaining <= targets["response"] * 0.5:
            result["response_status"] = "at_risk"
            result["actions"].append(f"WARNING: {response_remaining} min until response SLA breach. Ensure assignee is aware.")
        else:
            result["response_status"] = "ok"

    # Resolution SLA
    if resolution_remaining is not None:
        if resolution_remaining <= 0:
            result["resolution_status"] = "breached"
            result["actions"].append("IMMEDIATE: Resolution SLA breached. Escalate to L3/management.")
        elif resolution_remaining <= targets["resolution"] * 0.2:
            result["resolution_status"] = "critical"
            result["actions"].append(f"URGENT: Resolution SLA breaching in {resolution_remaining} min. Consider additional resources.")
        elif resolution_remaining <= targets["resolution"] * 0.5:
            result["resolution_status"] = "at_risk"
            result["actions"].append(f"Monitor: {resolution_remaining} min until resolution SLA. Check progress.")
        else:
            result["resolution_status"] = "ok"

    # Overall risk score (0-100, higher = more urgent)
    risk = 0
    if result.get("response_status") == "breached": risk += 50
    elif result.get("response_status") == "critical": risk += 40
    elif result.get("response_status") == "at_risk": risk += 20
    if result.get("resolution_status") == "breached": risk += 50
    elif result.get("resolution_status") == "critical": risk += 40
    elif result.get("resolution_status") == "at_risk": risk += 20
    result["risk_score"] = min(risk, 100)

    return result

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print('Usage: python sla_risk.py \'{"response_remaining_min": 5, "priority": "critical"}\'')
        sys.exit(1)
    data = json.loads(sys.argv[1])
    print(json.dumps(assess_risk(data), indent=2))
