# import smtplib
# from email.mime.text import MIMEText
# from email.mime.multipart import MIMEMultipart
# from email.utils import formataddr
# from app.config import SMTP_EMAIL, SMTP_PASSWORD

# # --- PROFESSIONAL HTML TEMPLATE ---
# def create_premium_email(name, subject, content):
#     """
#     Wraps the raw AI text in a beautiful HTML email template.
#     """
#     return f"""
#     <html>
#     <head>
#         <style>
#             body {{ font-family: 'Helvetica', 'Arial', sans-serif; background-color: #f6f6f6; margin: 0; padding: 0; }}
#             .container {{ max-width: 600px; margin: 20px auto; background: #ffffff; border-radius: 8px; overflow: hidden; box-shadow: 0 4px 15px rgba(0,0,0,0.1); }}
#             .header {{ background-color: #003366; color: white; padding: 20px; text-align: center; }}
#             .header h1 {{ margin: 0; font-size: 24px; letter-spacing: 1px; }}
#             .content {{ padding: 30px; color: #333333; line-height: 1.6; }}
#             .footer {{ background-color: #eeeeee; text-align: center; padding: 15px; font-size: 12px; color: #777777; }}
#             .button {{ display: inline-block; background-color: #d4af37; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px; margin-top: 20px; font-weight: bold; }}
#         </style>
#     </head>
#     <body>
#         <div class="container">
#             <div class="header">
#                 <h1>OMNISERVICES</h1>
#                 <p>Your Personal Concierge | Atlas AI</p>
#             </div>
#             <div class="content">
#                 <h2>{subject}</h2>
#                 <hr style="border: 0; border-top: 1px solid #eee;">
                
#                 <p><strong>Dear {name},</strong></p>
                
#                 {content}
                
#                 <br>
#                 <center>
#                     <a href="https://google.com" class="button">Contact an Agent</a>
#                 </center>
#             </div>
#             <div class="footer">
#                 <p>&copy; 2026 OmniServices Luxury Group. All rights reserved.</p>
#                 <p>New Delhi | Mumbai | Bangalore</p>
#             </div>
#         </div>
#     </body>
#     </html>
#     """

# def send_email_notification(to_email: str, name: str, subject: str, body: str):
#     """
#     Sends a formatted HTML email via Gmail SMTP.
#     """
#     try:
#         # --- FIX 1: CLEAN THE EMAIL ---
#         # Voice AIs often add spaces (e.g., " user@gmail.com "). This removes them.
#         clean_email = to_email.strip().replace(" ", "")

#         # Prepare Message
#         msg = MIMEMultipart()
#         msg['From'] = formataddr(('Atlas | OmniServices', SMTP_EMAIL))
#         msg['To'] = clean_email
#         msg['Subject'] = subject

#         # Apply Template
#         # Replace newlines with <br> so the email formatting looks correct
#         formatted_body = body.replace("\n", "<br>")
#         html_content = create_premium_email(name, subject, formatted_body)
        
#         # Attach HTML content
#         msg.attach(MIMEText(html_content, 'html'))

#         # Connect to Gmail Server
#         server = smtplib.SMTP('smtp.gmail.com', 587)
#         server.starttls()
#         server.login(SMTP_EMAIL, SMTP_PASSWORD)
        
#         # --- FIX 2: ROBUST SENDING ---
#         # Using sendmail explicitly prevents header parsing errors (555 Syntax Error)
#         server.sendmail(SMTP_EMAIL, clean_email, msg.as_string())
        
#         server.quit()
#         return {"status": "success", "message": f"Detailed email sent to {clean_email}"}

#     except Exception as e:
#         print(f"Email Error: {e}")
#         return {"status": "error", "message": str(e)}

import smtplib
import os
from dotenv import load_dotenv
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Load environment variables
load_dotenv()

# --- CONFIGURATION ---
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SENDER_EMAIL = os.getenv("SMTP_EMAIL")     # Ensure your .env uses this name
SENDER_PASSWORD = os.getenv("SMTP_PASSWORD") # Ensure your .env uses this name

# --- 1. THE BEAUTIFUL UI (HTML TEMPLATE) ---
def create_premium_email(name, subject, content):
    """
    Wraps the text in the Luxury OmniServices Design.
    """
    return f"""
    <html>
    <head>
        <style>
            body {{ font-family: 'Helvetica', 'Arial', sans-serif; background-color: #f8f9fa; margin: 0; padding: 0; }}
            .container {{ max-width: 600px; margin: 30px auto; background: #ffffff; border-radius: 12px; overflow: hidden; box-shadow: 0 10px 30px rgba(0,0,0,0.1); border: 1px solid #e9ecef; }}
            .header {{ background-color: #0f172a; color: white; padding: 30px; text-align: center; }}
            .header h1 {{ margin: 0; font-size: 24px; letter-spacing: 2px; font-family: 'Georgia', serif; }}
            .header p {{ margin: 5px 0 0; color: #94a3b8; font-size: 12px; text-transform: uppercase; letter-spacing: 1px; }}
            .content {{ padding: 40px 30px; color: #334155; line-height: 1.8; font-size: 15px; }}
            .highlight-box {{ background: #fff7ed; border-left: 4px solid #f97316; padding: 15px; margin: 20px 0; border-radius: 4px; color: #7c2d12; }}
            .footer {{ background-color: #f1f5f9; text-align: center; padding: 20px; font-size: 12px; color: #64748b; }}
            .button {{ display: inline-block; background-color: #f97316; color: white; padding: 12px 25px; text-decoration: none; border-radius: 6px; margin-top: 30px; font-weight: bold; }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>OMNISERVICES</h1>
                <p>Global Intelligence Unit</p>
            </div>
            <div class="content">
                <h2 style="color: #0f172a; margin-top: 0;">{subject}</h2>
                <hr style="border: 0; border-top: 1px solid #e2e8f0; margin: 20px 0;">
                
                <p><strong>Dear {name},</strong></p>
                
                <p>Here is the intelligence dossier you requested from the console.</p>
                
                <div class="highlight-box">
                    {content}
                </div>
                
                <center>
                    <a href="#" class="button">Access Full Dashboard</a>
                </center>
            </div>
            <div class="footer">
                <p>&copy; 2026 OmniServices Intelligence. All rights reserved.</p>
                <p>Sent via Neural Dispatch System</p>
            </div>
        </div>
    </body>
    </html>
    """

# --- 2. THE WORKING LOGIC (From your other project) ---
def send_email_notification(to_email: str, name: str, subject: str, body_text: str):
    
    # Validation
    if not to_email:
        return {"status": "error", "message": "No email provided"}
    
    if not SENDER_EMAIL or not SENDER_PASSWORD:
        return {"status": "error", "message": "Server credentials missing"}

    try:
        # Create the email object
        msg = MIMEMultipart()
        msg['From'] = f"OmniServices <{SENDER_EMAIL}>"
        msg['To'] = to_email.strip() # Strip spaces just to be safe
        msg['Subject'] = subject

        # Prepare Content (Convert text newlines to HTML breaks)
        html_body_content = body_text.replace("\n", "<br>")
        
        # Inject Content into UI Template
        final_html = create_premium_email(name, subject, html_body_content)

        # Attach HTML
        msg.attach(MIMEText(final_html, 'html'))

        # --- THE CONNECTION LOGIC (Proven to work) ---
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        
        # This is the line from your working project that fixes header issues
        server.send_message(msg) 
        
        server.quit()
        print(f"✅ Email sent successfully to {to_email}")
        return {"status": "success", "message": "Email sent"}

    except Exception as e:
        print(f"❌ Failed to send email: {e}")
        return {"status": "error", "message": str(e)}