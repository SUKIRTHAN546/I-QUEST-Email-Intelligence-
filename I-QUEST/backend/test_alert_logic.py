from datetime import datetime, timedelta
from alert_engine import compute_urgency, should_send_whatsapp

deadline = datetime.now() + timedelta(hours=20)

urgency, hours = compute_urgency(deadline)
print("Urgency:", urgency)

print("Send WhatsApp?",
      should_send_whatsapp("Critical", urgency))