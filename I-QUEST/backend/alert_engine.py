from datetime import datetime

def compute_urgency(deadline):
    if not deadline:
        return None, None

    now = datetime.now()
    hours_left = (deadline - now).total_seconds() / 3600

    if hours_left <= 0:
        return "EXPIRED", hours_left
    elif hours_left <= 24:
        return "CRITICAL", hours_left
    elif hours_left <= 48:
        return "REMINDER", hours_left
    else:
        return "NORMAL", hours_left

def should_send_whatsapp(category, urgency, sender):
    sender = sender.lower()

    # ❌ Never send for General
    if category != "Critical":
        return False

    # ❌ Never send expired
    if urgency in ["EXPIRED", None]:
        return False

    # ✅ Always send for placement / exams
    priority_sender_keywords = ["placement", "tpo", "exam", "coe", "hod"]
    if any(k in sender for k in priority_sender_keywords):
        return True

    # ✅ Send only if deadline is close
    if urgency in ["CRITICAL", "REMINDER"]:
        return True

    return False