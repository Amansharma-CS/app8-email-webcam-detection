import smtplib
from email.message import EmailMessage

sender = "aman2077sharma@gmail.com"
password = "kbuu fbuh cfpm siwv"
RECEIVER = "aman2077sharma@gmail.com"

def send_email(image_path):
    email_message = EmailMessage()
    email_message["subject"] = "NEW CHOR MILGAYO"
    email_message.set_content("PAKDA GYA SAADA")

    with open(image_path, "rb") as file:
        content = file.read()

    image_type = image_path.split('.')[-1].lower()
    email_message.add_attachment(content, maintype="image", subtype=image_type)

    gmail = smtplib.SMTP("smtp.gmail.com", 587)
    gmail.ehlo()
    gmail.starttls()
    gmail.login(sender, password)
    gmail.sendmail(sender, RECEIVER, email_message.as_string())
    gmail.quit()

if __name__ == "__main__":
    send_email(image_path="images/19.png")
