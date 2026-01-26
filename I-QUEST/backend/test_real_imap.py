from gmail_reader_imap import fetch_recent_emails
from classifier import classify_email
from summarizer import summarize_email
from deadline_extractor import extract_deadline
from alert_engine import compute_urgency, should_send_whatsapp
from whatsapp_service import send_whatsapp_alert

PHONE_NUMBER = "+91XXXXXXXXXX"  # your number

emails = fetch_recent_emails(5)

for email in emails:
    text = email["subject"] + ". " + email["body"]

    category = classify_email(email)
    deadline = extract_deadline(text)
    urgency, hours_left = compute_urgency(deadline)

    # 🔕 Ignore non-critical emails completely
    if category != "Critical":
        continue
    else:
        summary = summarize_email(text)
        if should_send_whatsapp(category, urgency, email["sender"]):
            message = f"""
            🚨 ACADEMIC ALERT

            {summary}

            Please check your email for details.
            """
            send_whatsapp_alert(PHONE_NUMBER, message)


        print("\n🚨 CRITICAL EMAIL DETECTED")
        print("SUMMARY:", summary)

