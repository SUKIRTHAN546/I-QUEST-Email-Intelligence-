CRITICAL_KEYWORDS = [
    "deadline", "mandatory", "urgent", "exam",
    "placement", "submit", "last date"
]

IMPORTANT_KEYWORDS = [
    "workshop", "fee", "registration",
    "assessment", "meeting"
]
PRIORITY_SENDERS = [ "placement@college.edu",
    "examcell@college.edu",
    "admin@college.edu"
]




def classify_email(email):
    score = 0
    text = (email["subject"] + " " + email["body"]).lower()

    for kw in CRITICAL_KEYWORDS:
        if kw in text:
            score += 2

    for kw in IMPORTANT_KEYWORDS:
        if kw in text:
            score += 1

    if email["sender"] in PRIORITY_SENDERS:
        score += 2

    if score >= 4:
        return "Critical"
    elif score >= 2:
        return "Important"
    else:
        return "General"
