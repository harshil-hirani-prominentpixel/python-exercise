import smtplib
from email.message import EmailMessage

msg = EmailMessage()
msg["Subject"] = "Project Update"
msg["From"] = "harshilhiranipatel007@gmail.com"
msg["To"] = ", ".join([
    "harshilhiranipatel007@gmail.com",
    "mkanzariya566@rku.ac.in",
    "harshil.hirani@prominentpixel.com"
    "maulik.kanzariya@prominentpixel.com"
])

msg.set_content("Hello everyone,\n\nThis is a test email sent via Python.\n\nRegards,\nHarshil Hirani")

smtp_server = "smtp.gmail.com"
smtp_port = 587

with smtplib.SMTP(smtp_server, smtp_port) as server:
    server.starttls() 
    server.login("harshilhiranipatel007@gmail.com", "hdicdjtksacybdpc")  
    server.send_message(msg)

print("Email sent successfully recipients!")
