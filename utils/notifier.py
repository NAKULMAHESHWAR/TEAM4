import smtplib
from email.message import EmailMessage

def send_email(to_email: str, content: str):
    msg = EmailMessage()
    msg["Subject"] = "Your Financial Advisory"
    msg["From"] = "bank.advisory@example.com"
    msg["To"] = to_email
    msg.set_content(content)

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login("your_email@gmail.com", "your_app_password")
        server.send_message(msg)


def send_whatsapp(content: str):
    # Placeholder for WhatsApp API (Twilio / Meta)
    print("WhatsApp message sent:")
    print(content)
