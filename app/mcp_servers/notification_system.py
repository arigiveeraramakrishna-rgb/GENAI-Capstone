from datetime import datetime

def send_notification(classification):
    case_id = "CASE-" + datetime.now().strftime("%Y%m%d%H%M%S")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    return {
        "notification_sent": True,
        "case_id": case_id,
        "timestamp": timestamp,
        "summary": f"Notification triggered for decision {classification}"
    }