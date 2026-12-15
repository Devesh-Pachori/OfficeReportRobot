import smtplib
from dotenv import load_dotenv
import os
from email.message import EmailMessage
#import pathlib

load_dotenv()

EMAIL_ADDRESS = os.getenv('EMAIL_ADDRESS')
EMAIL_PASSWORD = os.getenv('EMAIL_APP_PASSWORD')
SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 465

#pdf_path = pathlib.Path('output/report.pdf')

def send_email(to, subject, body, attachment):
    message = EmailMessage()
    message['From'] = EMAIL_ADDRESS
    message['to'] = to
    message['subject'] = subject
    message.set_content(body)
    message.add_attachment(attachment.read_bytes(), maintype = 'application',
                        subtype='pdf', filename = attachment.name)

    with smtplib.SMTP_SSL(SMTP_HOST,SMTP_PORT) as server:
        server.login(EMAIL_ADDRESS,EMAIL_PASSWORD)
        server.send_message(message)
