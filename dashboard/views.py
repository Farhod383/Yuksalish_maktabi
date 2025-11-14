from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from users.permissions import IsSuperAdmin, IsSchoolAdmin
from users.models import Student, User
from schools.models import School, Class, Subject
from attendance.models import Attendance
from grades.models import Grade
from coins.models import CoinTransaction


# 1. SUPER ADMIN DASHBOARD
class SuperAdminDashboard(APIView):
    permission_classes = [IsAuthenticated, IsSuperAdmin]

    def get(self, request):
        return Response({
            "schools": School.objects.count(),
            "admins": User.objects.filter(role="school_admin").count(),
            "teachers": User.objects.filter(role="teacher").count(),
            "parents": User.objects.filter(role="parent").count(),
            "students": Student.objects.count(),
        })


# 2. SCHOOL ADMIN DASHBOARD
class SchoolAdminDashboard(APIView):
    permission_classes = [IsAuthenticated, IsSchoolAdmin]

    def get(self, request):
        admin = request.user
        school = admin.school_admin  # OneToOne bog‘lanish School.admin

        return Response({
            "classes": school.classes.count(),
            "subjects": school.subjects.count(),
            "teachers": User.objects.filter(role="teacher", schoolsubjectclass__school_class__school=school).distinct().count(),
            "students": Student.objects.filter(school_class__school=school).count(),
            "attendance_today": Attendance.objects.filter(school_class__school=school).count(),
        })
from users.permissions import IsParent


class ParentDashboard(APIView):
    permission_classes = [IsAuthenticated, IsParent]

    def get(self, request):
        parent = request.user
        student = Student.objects.filter(parent=parent).first()

        if not student:
            return Response({"error": "Farzand topilmadi"})

        attendance_stats = {
            "present": Attendance.objects.filter(student=student, status="present").count(),
            "absent": Attendance.objects.filter(student=student, status="absent").count(),
            "late": Attendance.objects.filter(student=student, status="late").count(),
        }

        avg_grade = Grade.objects.filter(student=student).aggregate(models.Avg("value"))["value__avg"]

        balance = sum(CoinTransaction.objects.filter(student=student).values_list("amount", flat=True))

        return Response({
            "student": str(student),
            "attendance": attendance_stats,
            "average_grade": avg_grade or 0,
            "coin_balance": balance,
        })
