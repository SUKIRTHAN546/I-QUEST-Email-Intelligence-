import json
from classifier import classify_email

with open("/workspaces/I-QUEST-Email-Intelligence-/I-QUEST/data/sample_emails.json") as f:
    emails = json.load(f)

for email in emails:
    category = classify_email(email)
    print(f"ID: {email['id']} | Subject: {email['subject']}")
    print(" → Predicted Category:", category)
    print("-" * 60) 
    