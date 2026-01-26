from imapclient import IMAPClient
import pyzmail

HOST = "imap.gmail.com"
EMAIL = "sukirthanudhayakumar.2024.cse@rajalakshmi.edu.in"
PASSWORD = "zabe xotu izmo lvhl"

def fetch_recent_emails(limit=5):
    emails = []

    with IMAPClient(HOST, ssl=True) as server:
        server.login(EMAIL, PASSWORD)
        server.select_folder("INBOX")

        uids = server.search("ALL")[-limit:]

        for uid in uids:
            raw_msg = server.fetch(uid, ["BODY[]"])[uid][b"BODY[]"]
            message = pyzmail.PyzMessage.factory(raw_msg)

            subject = message.get_subject() or ""
            sender = message.get_addresses("from")[0][1] if message.get_addresses("from") else ""

            body = ""
            if message.text_part:
                body = message.text_part.get_payload().decode(
                    message.text_part.charset
                )

            emails.append({
                "sender": sender,      # ✅ ADD THIS
                "subject": subject,
                "body": body
            })

    return emails
