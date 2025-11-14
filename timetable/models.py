from django.db import models
from schools.models import TeacherSubjectClass, School


class Lesson(models.Model):
    WEEKDAYS = (
        ("mon", "Dushanba"),
        ("tue", "Seshanba"),
        ("wed", "Chorshanba"),
        ("thu", "Payshanba"),
        ("fri", "Juma"),
        ("sat", "Shanba"),
    )

    school = models.ForeignKey(School, on_delete=models.CASCADE, related_name="lessons")
    teacher_subject_class = models.ForeignKey(TeacherSubjectClass, on_delete=models.CASCADE, related_name="lessons")

    weekday = models.CharField(max_length=10, choices=WEEKDAYS)
    lesson_number = models.PositiveSmallIntegerField()  # 1-dars, 2-dars, 3-dars...

    start_time = models.TimeField()
    end_time = models.TimeField()

    def __str__(self):
        tsc = self.teacher_subject_class
        return f"{tsc.teacher.username} - {tsc.subject.name} - {tsc.school_class.name} ({self.weekday} #{self.lesson_number})"
