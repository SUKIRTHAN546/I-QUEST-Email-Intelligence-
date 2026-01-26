import time
from gmail_reader_imap import fetch_new_emails
from classifier import classify_email
from summarizer import summarize_email
from deadline_extractor import extract_deadline
from alert_engine import compute_urgency, should_send_whatsapp
from whatsapp_service import send_whatsapp_alert

PHONE_NUMBER = "+91XXXXXXXXXX"

print("📡 Real-time Academic Email Watcher started...")

while True:
    new_emails = fetch_new_emails()

    for email in new_emails:
        text = email["subject"] + ". " + email["body"]

        category = classify_email(email)

        if category != "Critical":
            continue

        deadline = extract_deadline(text)
        urgency, hours_left = compute_urgency(deadline)

        summary = summarize_email(text)

        print("\n🚨 NEW CRITICAL EMAIL")
        print("SUMMARY:", summary)

        if should_send_whatsapp(category, urgency, email["sender"]):
            message = f"""
🚨 ACADEMIC ALERT

{summary}

Please check your email.
"""
            send_whatsapp_alert(PHONE_NUMBER, message)

    # ⏱️ check inbox every 30 minutes
    time.sleep(1800)
