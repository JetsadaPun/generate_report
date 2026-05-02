# Django PDF Report Generator 📄🇹🇭

โปรเจกต์ Django สำหรับสร้างรายงานในรูปแบบไฟล์ PDF ที่รองรับภาษาไทยอย่างสมบูรณ์แบบ (ใช้ฟอนต์ TH Sarabun New) พร้อมหน้าตา UI ที่สวยงามและทันสมัย

## ✨ คุณสมบัติ (Features)
- 📝 **Form Input**: หน้าเว็บสำหรับกรอกหัวข้อและเนื้อหารายงาน
- 📂 **History List**: ระบบเก็บประวัติรายงานที่เคยสร้างไว้
- 🖨️ **PDF Generation**: สร้างไฟล์ PDF ทันทีหลังจากกรอกข้อมูล
- 🇹🇭 **Thai Font Support**: รองรับภาษาไทย สระไม่ลอย ด้วย `ReportLab` และฟอนต์ `TH Sarabun New`
- 🎨 **Premium UI**: ดีไซน์แบบ Dark Mode ที่ดูทันสมัยและใช้งานง่าย

## 🛠️ เทคโนโลยีที่ใช้ (Tech Stack)
- **Backend**: Django 4.2+
- **PDF Library**: ReportLab
- **Database**: SQLite (เริ่มต้น)
- **Frontend**: Vanilla CSS (Custom Design) + Google Fonts (Outfit)

## 🚀 วิธีการติดตั้งและรันโปรเจกต์

### 1. เตรียมสภาพแวดล้อม (Environment)
```bash
# สร้าง Virtual Environment
python -m venv venv

# เปิดการใช้งาน Virtual Environment (macOS/Linux)
source venv/bin/activate

# เปิดการใช้งาน Virtual Environment (Windows)
venv\Scripts\activate
```

### 2. ติดตั้ง Library ที่จำเป็น
```bash
pip install django reportlab
```

### 3. เตรียมฐานข้อมูล
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. รันโปรเจกต์
```bash
python manage.py runserver 8001
```
จากนั้นเปิด Browser ไปที่ [http://127.0.0.1:8001/](http://127.0.0.1:8001/)

## 📂 โครงสร้างโฟลเดอร์ที่สำคัญ
- `myapp/models.py`: โครงสร้างฐานข้อมูลสำหรับเก็บรายงาน
- `myapp/views.py`: ส่วนควบคุม Logic ของหน้าเว็บและการส่งไฟล์ PDF
- `myapp/utils.py`: หัวใจสำคัญของการสร้างไฟล์ PDF และการตั้งค่าฟอนต์ไทย
- `myapp/static/fonts/`: ที่เก็บไฟล์ฟอนต์ `.ttf` สำหรับใช้ในรายงาน

---
สร้างโดย Antigravity AI Coding Assistant 🚀
