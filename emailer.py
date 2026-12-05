import smtplib
from email.message import EmailMessage
from pathlib import Path

def send_email(smtp_user: str, smtp_pass: str, to_address: str, subject: str, body_html: str, attachments=None, smtp_server: str = 'smtp.gmail.com', smtp_port: int = 587):
    msg = EmailMessage()
    msg['Subject'] = subject
    msg['From'] = smtp_user
    msg['To'] = to_address
    msg.set_content('This email contains an HTML body. Please view in an HTML-capable client.')
    msg.add_alternative(body_html, subtype='html')
    for path in (attachments or []):
        p = Path(path)
        if not p.exists():
            continue
        data = p.read_bytes()
        if p.suffix.lower() == '.html':
            msg.add_attachment(data, maintype='text', subtype='html', filename=p.name)
        else:
            msg.add_attachment(data, maintype='application', subtype='octet-stream', filename=p.name)
    with smtplib.SMTP(smtp_server, smtp_port) as s:
        s.starttls()
        s.login(smtp_user, smtp_pass)
        s.send_message(msg)
