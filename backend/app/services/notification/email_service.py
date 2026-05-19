import aiosmtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
from typing import List, Dict, Any, Optional
from app.config import settings


class EmailService:
    """Service to send email notifications"""

    def __init__(self):
        self.smtp_host = settings.SMTP_HOST
        self.smtp_port = settings.SMTP_PORT
        self.smtp_username = settings.SMTP_USERNAME
        self.smtp_password = settings.SMTP_PASSWORD
        self.from_email = settings.SMTP_FROM_EMAIL
        self.from_name = settings.SMTP_FROM_NAME

    async def send_email(
        self,
        to_email: str,
        subject: str,
        body_text: str,
        body_html: Optional[str] = None,
        attachments: Optional[List[Dict[str, Any]]] = None,
    ) -> bool:
        """Send email with optional attachments"""

        # Check if SMTP is configured
        if not self.smtp_username or not self.smtp_password:
            print("SMTP not configured. Email would be sent:")
            print(f"To: {to_email}")
            print(f"Subject: {subject}")
            print(f"Body: {body_text}")
            return True  # Mock success for MVP

        try:
            # Create message
            message = MIMEMultipart("alternative")
            message["From"] = f"{self.from_name} <{self.from_email}>"
            message["To"] = to_email
            message["Subject"] = subject

            # Add text and HTML parts
            message.attach(MIMEText(body_text, "plain"))
            if body_html:
                message.attach(MIMEText(body_html, "html"))

            # Add attachments
            if attachments:
                for attachment in attachments:
                    part = MIMEBase("application", "octet-stream")
                    part.set_payload(attachment["content"])
                    encoders.encode_base64(part)
                    part.add_header(
                        "Content-Disposition",
                        f"attachment; filename= {attachment['filename']}",
                    )
                    message.attach(part)

            # Send email
            await aiosmtplib.send(
                message,
                hostname=self.smtp_host,
                port=self.smtp_port,
                username=self.smtp_username,
                password=self.smtp_password,
                start_tls=True,
            )

            return True

        except Exception as e:
            print(f"Error sending email: {str(e)}")
            return False

    async def send_product_listing_report(
        self,
        to_email: str,
        products_data: List[Dict[str, Any]],
        excel_attachment: bytes,
    ) -> bool:
        """Send product listing report email"""

        # Count products by status
        total_products = len(products_data)
        listed_count = sum(1 for p in products_data if p.get("listing_status") == "listed_successfully")
        failed_count = sum(1 for p in products_data if p.get("listing_status") == "failed")

        subject = f"Listora AI - Product Listing Report ({total_products} products)"

        body_text = f"""
Hello,

Your product listing workflow has been completed!

Summary:
- Total Products Processed: {total_products}
- Successfully Listed: {listed_count}
- Failed: {failed_count}

Please find the detailed Excel report attached.

Products Processed:
"""
        for product in products_data:
            body_text += f"\n- {product.get('product_name')}: {product.get('listing_status')}"

        body_text += """

Thank you for using Listora AI!

Best regards,
Listora AI Team
"""

        body_html = f"""
<html>
<head></head>
<body>
    <h2>Product Listing Report</h2>
    <p>Hello,</p>
    <p>Your product listing workflow has been completed!</p>

    <h3>Summary:</h3>
    <ul>
        <li><strong>Total Products Processed:</strong> {total_products}</li>
        <li><strong>Successfully Listed:</strong> {listed_count}</li>
        <li><strong>Failed:</strong> {failed_count}</li>
    </ul>

    <p>Please find the detailed Excel report attached.</p>

    <h3>Products Processed:</h3>
    <ul>
"""
        for product in products_data:
            body_html += f"<li>{product.get('product_name')}: <strong>{product.get('listing_status')}</strong></li>"

        body_html += """
    </ul>

    <p>Thank you for using Listora AI!</p>
    <p>Best regards,<br>Listora AI Team</p>
</body>
</html>
"""

        attachments = [
            {
                "filename": "product_listing_report.xlsx",
                "content": excel_attachment,
            }
        ]

        return await self.send_email(to_email, subject, body_text, body_html, attachments)

    def generate_whatsapp_message(self, products_data: List[Dict[str, Any]]) -> str:
        """Generate WhatsApp-style message content"""

        total_products = len(products_data)
        listed_count = sum(1 for p in products_data if p.get("listing_status") == "listed_successfully")
        failed_count = sum(1 for p in products_data if p.get("listing_status") == "failed")

        message = f"""
🚀 *Listora AI - Product Listing Update*

✅ Total Products: {total_products}
✅ Successfully Listed: {listed_count}
❌ Failed: {failed_count}

*Products:*
"""
        for product in products_data:
            status_emoji = "✅" if product.get("listing_status") == "listed_successfully" else "❌"
            message += f"\n{status_emoji} {product.get('product_name')}"

        message += "\n\n📊 Check your email for detailed Excel report!"

        return message.strip()
