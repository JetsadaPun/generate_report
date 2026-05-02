from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .forms import ReportForm
from .models import Report
from .utils import render_to_pdf_reportlab

# View สำหรับแสดงหน้ารายการรายงานทั้งหมด
def report_list(request):
    reports = Report.objects.all().order_by('-created_at')
    return render(request, 'myapp/report_list.html', {'reports': reports})

# View สำหรับหน้าสร้างรายงานใหม่ (รองรับทั้ง GET และ POST)
def create_report(request):
    if request.method == 'POST':
        form = ReportForm(request.POST)
        if form.is_valid():
            report = form.save()
            # เมื่อบันทึกสำเร็จ ให้เปลี่ยนเส้นทางไปยังหน้าแสดงผล PDF
            return redirect('render_pdf', pk=report.pk)
    else:
        form = ReportForm()
    return render(request, 'myapp/report_form.html', {'form': form})

# View สำหรับการสร้างและส่งไฟล์ PDF กลับไปยังผู้ใช้
def render_pdf_view(request, pk):
    # ค้นหาข้อมูลรายงานตาม ID (Primary Key)
    report = get_object_or_404(Report, pk=pk)
    # เรียกใช้ฟังก์ชันแปลงข้อมูลเป็น PDF
    pdf = render_to_pdf_reportlab(report)
    
    # ส่งไฟล์กลับในรูปแบบ HTTP Response พร้อมกำหนด Content Type เป็น PDF
    response = HttpResponse(content_type='application/pdf')
    filename = f"Report_{report.pk}.pdf"
    content = f"inline; filename={filename}" # ให้แสดงผลบน Browser เลย (inline)
    response['Content-Disposition'] = content
    response.write(pdf)
    return response
