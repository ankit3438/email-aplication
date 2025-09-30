import tkinter as tk
from tkinter import messagebox
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import os

# ---------- CONFIG ----------
SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 587
EMAIL_ADDRESS = "ankitjha481@gmail.com"
EMAIL_PASSWORD = "zpdzaeueczlkdzyz"  # Gmail App Password (without spaces)

# ---------- PREDEFINED TEMPLATE ----------
SUBJECT = "Application for Java Developer/SDE Position"
BODY = """
Hii,<br><br>
I am looking for <b>Java Developer/SDE position</b>. Please find my attached resume for the Java Developer position. I am currently working in <b>TATA Consultancy Services(TCS)</b> and having over 2.5 years of experience in backend development using Java and Spring Boot and other microservices technology.<br><br>
My Key TechStack: <b>Microservices + Monolithic Application, Java(Core+Advance), SpringBoot, AWS, RabbitMQ, Kafka, JWT, OAuth 2.0, Session based + Stateless Authentication, Memory Caching</b>, etc...<br><br>
I am looking forward to hearing from you about the position.<br>
Please let me know if you have any questions or any other information required. I am open for any Technical discussion :)<br><br>
Thanks and regards,<br>
<b>Ankit Jha</b><br>
+91-8744018978<br>
ankitjha481@gmail.com<br>
<b>Linkedin :</b> https://www.linkedin.com/in/ankit-jha-5330621ab/<br>
<b>Portfolio :</b> https://portfolio-site-grd1.onrender.com/<br>
<b>Please check out some of my work/projects :</b> https://github.com/ankit3438/<br>
"""

# ---------- FILE ATTACHMENTS ----------
RESUME_PATH = "Ankit Jha Resume.pdf"        # replace with your actual file path
COVER_LETTER_PATH = "cover letter.pdf"      # replace with your actual file path

# ---------- EMAIL FUNCTION ----------
def send_email(to):
    try:
        msg = MIMEMultipart()
        msg["From"] = EMAIL_ADDRESS
        msg["To"] = to
        msg["Subject"] = SUBJECT

        # Attach HTML body
        msg.attach(MIMEText(BODY, "html"))  # <-- Changed from "plain" to "html"

        # Attach resume & cover letter
        for file_path in [RESUME_PATH, COVER_LETTER_PATH]:
            if os.path.exists(file_path):
                with open(file_path, "rb") as f:
                    part = MIMEBase("application", "octet-stream")
                    part.set_payload(f.read())
                    encoders.encode_base64(part)
                    part.add_header(
                        "Content-Disposition",
                        f"attachment; filename={os.path.basename(file_path)}",
                    )
                    msg.attach(part)
            else:
                status_label.config(text=f"File not found: {file_path}", fg="red")
                return

        # Send email
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
            server.starttls()
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            server.send_message(msg)

        status_label.config(text=f"✅ Email sent to {to}", fg="green")
    except Exception as e:
        status_label.config(text=f"❌ Error: {str(e)}", fg="red")

# ---------- GUI ----------
def on_send():
    to = entry_to.get().strip()
    if not to:
        status_label.config(text="⚠ Please enter recipient email", fg="orange")
        return
    status_label.config(text="Sending...", fg="blue")
    root.after(100, lambda: send_email(to))

# Create Tkinter window
root = tk.Tk()
root.title("Job Application Mailer")
root.geometry("400x180")

tk.Label(root, text="Recipient Email:").pack(pady=5)
entry_to = tk.Entry(root, width=40)
entry_to.pack(pady=5)

btn_send = tk.Button(root, text="Send Email", command=on_send, bg="blue", fg="white")
btn_send.pack(pady=5)

# Status label for success/error messages
status_label = tk.Label(root, text="", fg="black")
status_label.pack(pady=5)

root.mainloop()
