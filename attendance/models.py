from django.db import models
from users.models import Student
from schools.models import Class


class Attendance(models.Model):
    STATUS_CHOICES = (
        ("present", "Keldi"),
        ("absent", "Kelmedi"),
        ("late", "Kechikdi"),
    )

    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    school_class = models.ForeignKey(Class, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    reason = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return f"{self.student} - {self.status} - {self.date}"
