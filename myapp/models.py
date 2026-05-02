from django.db import models

# Model สำหรับเก็บข้อมูลรายงานที่ผู้ใช้กรอก
class Report(models.Model):
    title = models.CharField(max_length=200)      # หัวข้อรายงาน
    content = models.TextField()                 # เนื้อหารายงาน
    created_at = models.DateTimeField(auto_now_add=True) # วันที่สร้างเอกสารอัตโนมัติ

    def __str__(self):
        return self.title
