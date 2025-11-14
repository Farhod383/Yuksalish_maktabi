from django.db import models
from users.models import Student, User


class CoinTransaction(models.Model):
    teacher = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, limit_choices_to={"role": "teacher"})
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    amount = models.IntegerField()  # plus/minus
    reason = models.CharField(max_length=255)

    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        sign = "+" if self.amount > 0 else ""
        return f"{self.student} {sign}{self.amount} ({self.reason})"
