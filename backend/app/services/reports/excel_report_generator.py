from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill
from typing import List, Dict, Any
import io


class ExcelReportGenerator:
    """Generate Excel reports for product listings"""

    def generate_product_report(self, products_data: List[Dict[str, Any]]) -> bytes:
        """Generate Excel report for products"""
        wb = Workbook()
        ws = wb.active
        ws.title = "Product Listing Report"

        # Define headers
        headers = [
            "Product ID",
            "Product Name",
            "SKU",
            "Marketplace",
            "Listing Status",
            "Instagram Post Status",
            "Error Message",
            "Created Date",
            "Updated Date",
            "Approved By User",
            "Final Notes",
        ]

        # Style for headers
        header_font = Font(bold=True, color="FFFFFF")
        header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
        header_alignment = Alignment(horizontal="center", vertical="center")

        # Write headers
        for col_num, header in enumerate(headers, 1):
            cell = ws.cell(row=1, column=col_num)
            cell.value = header
            cell.font = header_font
            cell.fill = header_fill
            cell.alignment = header_alignment

        # Write data
        for row_num, product in enumerate(products_data, 2):
            ws.cell(row=row_num, column=1).value = product.get("product_id", "")
            ws.cell(row=row_num, column=2).value = product.get("product_name", "")
            ws.cell(row=row_num, column=3).value = product.get("sku", "")
            ws.cell(row=row_num, column=4).value = product.get("marketplace", "")
            ws.cell(row=row_num, column=5).value = product.get("listing_status", "")
            ws.cell(row=row_num, column=6).value = product.get("instagram_post_status", "")
            ws.cell(row=row_num, column=7).value = product.get("error_message", "")
            ws.cell(row=row_num, column=8).value = product.get("created_date", "")
            ws.cell(row=row_num, column=9).value = product.get("updated_date", "")
            ws.cell(row=row_num, column=10).value = "Yes" if product.get("approved_by_user") else "No"
            ws.cell(row=row_num, column=11).value = product.get("final_notes", "")

        # Adjust column widths
        for col in ws.columns:
            max_length = 0
            column = col[0].column_letter
            for cell in col:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = min(max_length + 2, 50)
            ws.column_dimensions[column].width = adjusted_width

        # Save to bytes
        excel_file = io.BytesIO()
        wb.save(excel_file)
        excel_file.seek(0)

        return excel_file.getvalue()
