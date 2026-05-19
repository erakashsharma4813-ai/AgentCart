from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import StreamingResponse
from app.database import get_database
from app.utils.auth import get_current_active_user
from app.services.reports.excel_report_generator import ExcelReportGenerator
from app.services.notification.email_service import EmailService
from app.services.agents import ReportAgent
from typing import List
import io

router = APIRouter(prefix="/reports", tags=["Reports"])


@router.get("/excel")
async def download_excel_report(product_ids: str, current_user: dict = Depends(get_current_active_user)):
    """Download Excel report for products"""
    db = get_database()

    # Parse product IDs
    product_id_list = [pid.strip() for pid in product_ids.split(",") if pid.strip()]

    # Generate report using agent
    agent = ReportAgent()
    result = await agent.execute({"product_ids": product_id_list})

    if not result.get("success"):
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=result.get("error"))

    report_data = result["report_data"]

    # Generate Excel file
    generator = ExcelReportGenerator()
    excel_bytes = generator.generate_product_report(report_data)

    # Return as downloadable file
    return StreamingResponse(
        io.BytesIO(excel_bytes),
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": "attachment; filename=product_listing_report.xlsx"},
    )


@router.post("/email")
async def send_email_report(product_ids: List[str], current_user: dict = Depends(get_current_active_user)):
    """Send email report for products"""
    db = get_database()

    # Generate report using agent
    agent = ReportAgent()
    result = await agent.execute({"product_ids": product_ids})

    if not result.get("success"):
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=result.get("error"))

    report_data = result["report_data"]

    # Generate Excel file
    generator = ExcelReportGenerator()
    excel_bytes = generator.generate_product_report(report_data)

    # Send email
    email_service = EmailService()
    success = await email_service.send_product_listing_report(
        to_email=current_user["email"], products_data=report_data, excel_attachment=excel_bytes
    )

    if not success:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Failed to send email")

    return {"message": "Email report sent successfully"}


@router.post("/whatsapp-message")
async def generate_whatsapp_message(product_ids: List[str], current_user: dict = Depends(get_current_active_user)):
    """Generate WhatsApp message content for products"""
    # Generate report using agent
    agent = ReportAgent()
    result = await agent.execute({"product_ids": product_ids})

    if not result.get("success"):
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=result.get("error"))

    report_data = result["report_data"]

    # Generate WhatsApp message
    email_service = EmailService()
    message = email_service.generate_whatsapp_message(report_data)

    return {"message": message}
