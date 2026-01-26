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

    print("\nSUBJECT:", email["subject"])
    print("CATEGORY:", category)
    print("DEADLINE:", deadline)
    print("URGENCY:", urgency)

    if category in ["Critical", "Important"]:
        summary = summarize_email(text)
        print("SUMMARY:", summary)

    if should_send_whatsapp(category, urgency):
        message = f"""
⚠️ URGENT ACADEMIC ALERT

{summary}

Deadline in {int(hours_left)} hours.
Please check your email.
"""
        send_whatsapp_alert(PHONE_NUMBER, message)

    print("-" * 60)
