from app.mcp_servers.notification_system import send_notification

def compliance_agent(decision_result):
    classification = decision_result["classification"]

    if classification == "Approve":
        action_taken = "Loan approved and applicant notified"
    elif classification == "Reject":
        action_taken = "Loan rejected and applicant notified"
    else:
        action_taken = "Manual review required and reviewer notified"

    notification_result = send_notification(classification)

    return {
        "action_taken": action_taken,
        "notification_sent": notification_result["notification_sent"],
        "case_id": notification_result["case_id"],
        "timestamp": notification_result["timestamp"],
        "summary": notification_result["summary"]
    }