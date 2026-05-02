import os
from io import BytesIO
from django.http import HttpResponse
from django.conf import settings
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# ค้นหาตำแหน่งโฟลเดอร์ฟอนต์ในโปรเจกต์
FONT_DIR = os.path.join(settings.BASE_DIR, 'myapp', 'static', 'fonts')

# ลงทะเบียนฟอนต์ภาษาไทย (TH Sarabun New) เพื่อใช้ใน ReportLab
pdfmetrics.registerFont(TTFont('ThaiFont', os.path.join(FONT_DIR, 'ThaiFont-Regular.ttf')))
pdfmetrics.registerFont(TTFont('ThaiFont-Bold', os.path.join(FONT_DIR, 'ThaiFont-Bold.ttf')))

# ฟังก์ชันหลักสำหรับแปลงข้อมูล Model เป็นไฟล์ PDF
def render_to_pdf_reportlab(report):
    buffer = BytesIO()
    # ตั้งค่าเอกสารขนาด A4 และขอบกระดาษ
    doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=72, leftMargin=72, topMargin=72, bottomMargin=18)
    
    styles = getSampleStyleSheet()
    
    # กำหนดรูปแบบตัวอักษรสำหรับส่วนต่างๆ (หัวข้อ, เนื้อหาปกติ, ตัวหนา)
    styles.add(ParagraphStyle(
        name='ThaiTitle', 
        fontName='ThaiFont-Bold', 
        fontSize=24, 
        leading=30, 
        textColor=colors.HexColor("#6366f1"), 
        alignment=1, 
        spaceAfter=20
    ))
    
    styles.add(ParagraphStyle(
        name='ThaiNormal', 
        fontName='ThaiFont', 
        fontSize=16, # ปรับขนาดให้เหมาะกับ Sarabun
        leading=22
    ))
    
    styles.add(ParagraphStyle(
        name='ThaiBold', 
        fontName='ThaiFont-Bold', 
        fontSize=16, 
        leading=22
    ))

    elements = []

    # เพิ่มหัวข้อรายงาน (Header)
    elements.append(Paragraph("รายงานฉบับเป็นทางการ", styles['ThaiTitle']))
    elements.append(Paragraph("(Official Report)", styles['ThaiNormal']))
    elements.append(Spacer(1, 0.5 * inch))

    # เพิ่มข้อมูลเมตา (Meta Info)
    elements.append(Paragraph(f"<b>หัวข้อ:</b> {report.title}", styles['ThaiNormal']))
    elements.append(Paragraph(f"<b>วันที่:</b> {report.created_at.strftime('%d/%m/%Y %H:%M')}", styles['ThaiNormal']))
    elements.append(Paragraph(f"<b>รหัสเอกสาร:</b> #REP-{report.pk:05d}", styles['ThaiNormal']))
    elements.append(Spacer(1, 0.5 * inch))

    # เพิ่มเนื้อหาหลัก
    elements.append(Paragraph("<b>เนื้อหารายงาน:</b>", styles['ThaiBold']))
    # แปลง \n เป็น <br/> เพื่อให้ ReportLab แสดงผลการขึ้นบรรทัดใหม่ได้ถูกต้อง
    elements.append(Paragraph(report.content.replace('\n', '<br/>'), styles['ThaiNormal']))

    # สร้างเอกสาร PDF
    doc.build(elements)
    
    pdf = buffer.getvalue()
    buffer.close()
    return pdf
