from config import PRIORITY_SENDERS

def classify_email(email):
    sender = email.get("sender", "").lower()
    subject = email.get("subject", "").lower()
    body = email.get("body", "").lower()

    text = subject + " " + body

    # 🔴 STEP 1: Sender-based override (HIGHEST PRIORITY)
    for category, keywords in PRIORITY_SENDERS.items():
        for kw in keywords:
            if kw in sender:
                return "Critical"

    # 🟠 STEP 2: Content-based NLP / keyword logic
    critical_keywords = ["mandatory", "deadline", "last date", "final", "immediate"]
    important_keywords = ["submit", "registration", "apply", "exam"]

    if any(k in text for k in critical_keywords):
        return "Critical"
    elif any(k in text for k in important_keywords):
        return "Important"
    else:
        return "General"
