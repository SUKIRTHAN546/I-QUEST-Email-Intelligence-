import json
from classifier import classify_email
from deadline_extractor import extract_deadline
from summarizer import summarize_email
from alert_engine import compute_urgency, should_send_whatsapp
from whatsapp_service import send_whatsapp_alert

PHONE_NUMBER = "+91XXXXXXXXXX"

with open("I-QUEST/data/sample_emails.json") as f:
    emails = json.load(f)

for email in emails:
    text = email["subject"] + ". " + email["body"]

    category = classify_email(email)
    deadline = extract_deadline(text)
    urgency, hours_left = compute_urgency(deadline)

    print("\nID:", email["id"])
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

    print("-" * 70)
