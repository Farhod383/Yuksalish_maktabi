from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class Roles(models.TextChoices):
        SUPER_ADMIN = "super_admin", "Super Admin"
        SCHOOL_ADMIN = "school_admin", "School Admin"
        TEACHER = "teacher", "Teacher"
        PARENT = "parent", "Parent"

    role = models.CharField(
        max_length=20,
        choices=Roles.choices,
        default=Roles.PARENT,
    )

    phone = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return f"{self.username} - {self.role}"
class Student(models.Model):
    parent = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={"role": "parent"})
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    school_class = models.ForeignKey("schools.Class", on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
