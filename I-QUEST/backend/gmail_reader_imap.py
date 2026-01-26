from imapclient import IMAPClient
import pyzmail
import os

HOST = "imap.gmail.com"
EMAIL = "sukirthanudhayakumar.2024.cse@rajalakshmi.edu.in"
PASSWORD = "zabe xotu izmo lvhl"

PROCESSED_FILE = "processed_ids.txt"

def load_processed_ids():
    if not os.path.exists(PROCESSED_FILE):
        return set()
    with open(PROCESSED_FILE, "r") as f:
        return set(f.read().splitlines())

def save_processed_id(uid):
    with open(PROCESSED_FILE, "a") as f:
        f.write(str(uid) + "\n")


def fetch_new_emails():
    processed = load_processed_ids()
    emails = []

    with IMAPClient(HOST, ssl=True) as server:
        server.login(EMAIL, PASSWORD)
        server.select_folder("INBOX")

        uids = server.search("ALL")

        for uid in uids:
            if str(uid) in processed:
                continue   # 🔑 already handled

            raw_msg = server.fetch(uid, ["BODY[]"])[uid][b"BODY[]"]
            message = pyzmail.PyzMessage.factory(raw_msg)

            sender = message.get_addresses("from")[0][1]
            subject = message.get_subject() or ""

            body = ""
            if message.text_part:
                body = message.text_part.get_payload().decode(
                    message.text_part.charset
                )

            emails.append({
                "uid": uid,
                "sender": sender,
                "subject": subject,
                "body": body
            })

            save_processed_id(uid)

    return emails

