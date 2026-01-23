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

def should_send_whatsapp(category, urgency_level):
    if category != "Critical":
        return False

    if urgency_level in ["CRITICAL", "REMINDER"]:
        return True

    return False