from django import forms
from .models import Report

# Form สำหรับรับข้อมูลจากหน้าเว็บ โดยผูกกับ Model Report
class ReportForm(forms.ModelForm):
    class Meta:
        model = Report
        fields = ['title', 'content']
        # กำหนด CSS Class และ Placeholder ให้กับแต่ละฟิลด์
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'กรอกหัวข้อรายงาน'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'กรอกเนื้อหารายงาน...', 'rows': 5}),
        }
