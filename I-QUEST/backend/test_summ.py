import json
from summarizer import summarize_email
from classifier import classify_email
with open("/workspaces/I-QUEST-Email-Intelligence-/I-QUEST/data/sample_emails.json") as f:
    emails = json.load(f)

print("Total emails:", len(emails))

for email in emails:
    category = classify_email(email)
    print("CATEGORY:", category)

    if category in ["Critical", "Important"]:
        text = email["subject"] + ". " + email["body"]
        summary = summarize_email(text)

        print("SUMMARY:", summary)
        print("-" * 60)
