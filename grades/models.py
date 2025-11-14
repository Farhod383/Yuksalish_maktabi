from django.db import models
from users.models import Student, User
from schools.models import Subject, Class


class Grade(models.Model):
    GRADE_TYPE = (
        ("5", "5 ballik"),
        ("100", "100 ballik"),
    )

    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    teacher = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={"role": "teacher"})
    school_class = models.ForeignKey(Class, on_delete=models.CASCADE)

    grade_type = models.CharField(max_length=10, choices=GRADE_TYPE)
    value = models.PositiveIntegerField()

    date = models.DateField(auto_now_add=True)
    comment = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return f"{self.student} - {self.value}"
