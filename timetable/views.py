from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from users.permissions import IsSchoolAdmin, IsTeacher, IsParent
from users.models import Student
from .models import Lesson
from .serializers import LessonSerializer


# 1. MAKTAB ADMINI – JADVAL YARATADI
class LessonCreateView(generics.CreateAPIView):
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializer
    permission_classes = [IsAuthenticated, IsSchoolAdmin]


# 2. O'QITUVCHI – O'Z JADVALINI KO'RADI
class TeacherLessonsView(generics.ListAPIView):
    serializer_class = LessonSerializer
    permission_classes = [IsAuthenticated, IsTeacher]

    def get_queryset(self):
        teacher = self.request.user
        return Lesson.objects.filter(teacher_subject_class__teacher=teacher).order_by("weekday", "lesson_number")


# 3. OTA-ONA – FARZANDI SINFI JADVALINI KO'RADI
class ParentClassLessonsView(generics.ListAPIView):
    serializer_class = LessonSerializer
    permission_classes = [IsAuthenticated, IsParent]

    def get_queryset(self):
        parent = self.request.user
        # oddiy holat: bitta farzandli deb olayapmiz
        student = Student.objects.filter(parent=parent).first()
        if not student:
            return Lesson.objects.none()
        return Lesson.objects.filter(
            teacher_subject_class__school_class=student.school_class
        ).order_by("weekday", "lesson_number")
