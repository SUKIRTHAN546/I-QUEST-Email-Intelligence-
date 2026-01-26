import re
from datetime import datetime

# Common academic date patterns
DATE_PATTERNS = [
     # 21 January 2026 / 21 Jan 2026
    r"\b(\d{1,2}\s+[A-Za-z]+\s+\d{4})\b",

    # 21/01/2026
    r"\b(\d{1,2}/\d{1,2}/\d{4})\b",                                           
]

# Time patterns like 5 PM, 11:59 PM, 17:00
TIME_PATTERN = r"\b(\d{1,2}:\d{2}\s?(?:AM|PM)|\d{1,2}\s?(?:AM|PM))\b"


from dateutil import parser

def extract_deadline(text: str):
    print("🔍 TEXT RECEIVED:", text)
    now = datetime.now()

    if "today" in text.lower():
        return now.replace(hour=23, minute=59, second=0)

    if "tomorrow" in text.lower():
        tomorrow = now + timedelta(days=1)
        return tomorrow.replace(hour=23, minute=59, second=0)

    for pattern in DATE_PATTERNS:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            date_str = match.group(1)
            try:
                deadline = parser.parse(date_str, fuzzy=True)
                if deadline.hour == 0 and deadline.minute == 0:
                        deadline = deadline.replace(hour=23, minute=59)
                return deadline
            except:
                return None

    return None
