import os 
from dotenv import load_dotenv
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
load_dotenv()

BASE_URL=os.getenv("BASE_URL")
EMAIL_SUBJECT_VERIFY=os.getenv("EMAIL_SUBJECT_VERIFY")
EMAIL_FROM=os.getenv("EMAIL_FROM")
EMAIL_HOST = os.getenv("EMAIL_HOST", "smtp.gmail.com")
EMAIL_PORT=os.getenv("EMAIL_PORT")
EMAIL_USER=os.getenv("EMAIL_USER")
EMAIL_PASS=os.getenv("EMAIL_PASS")

def send_email(to_email,subject,text_content,html_content):
    try:
        message=MIMEMultipart("alternatives")
        message["FROM"]=EMAIL_FROM
        message["SUBJECT"]=subject
        message["TO"]=to_email

        message.attach(MIMEText(text_content,"plain"))
        message.attach(MIMEText(html_content,"html"))

        with smtplib.SMTP(EMAIL_HOST, EMAIL_PORT) as server:
            server.starttls()
            server.login(EMAIL_USER, EMAIL_PASS)
            server.sendmail(EMAIL_FROM, to_email, message.as_string())

    except Exception as e:
        raise Exception(f"Email sending failed: {str(e)}")

def send_verification_email(email,token):

    verify_link=f"{BASE_URL}/verify-email/{token}"
    
    text_content = f"""
Welcome!

Please verify your email using the link below:
{verify_link}

If you did not create this account, ignore this email.
"""

    html_content = f"""
<html>
    <body>
        <h2>Welcome to Our Platform 🚀</h2>
        <p>Thanks for registering!</p>
        <p>
            <a href="{verify_link}" 
               style="background-color:#2196F3;color:white;padding:10px 15px;text-decoration:none;">
               Verify Email
            </a>
        </p>
        <p>If you did not create this account, ignore this email.</p>
    </body>
</html>
"""
    send_email(email, EMAIL_SUBJECT_VERIFY, text_content, html_content)