from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from users.permissions import IsSuperAdmin, IsSchoolAdmin
from .models import School, Class, Subject, TeacherSubjectClass
from .serializers import (
    SchoolSerializer,
    ClassSerializer,
    SubjectSerializer,
    TeacherSubjectClassSerializer
)

# 1. SUPER ADMIN → MAKTAB YARATADI
class SchoolCreateView(generics.CreateAPIView):
    queryset = School.objects.all()
    serializer_class = SchoolSerializer
    permission_classes = [IsAuthenticated, IsSuperAdmin]


# 2. SCHOOL ADMIN → SINF YARATADI
class ClassCreateView(generics.CreateAPIView):
    queryset = Class.objects.all()
    serializer_class = ClassSerializer
    permission_classes = [IsAuthenticated, IsSchoolAdmin]


# 3. SCHOOL ADMIN → FAN YARATADI
class SubjectCreateView(generics.CreateAPIView):
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer
    permission_classes = [IsAuthenticated, IsSchoolAdmin]


# 4. SCHOOL ADMIN → TEACHER → CLASS → SUBJECT BIRIKTIRADI
class TeacherSubjectClassCreateView(generics.CreateAPIView):
    queryset = TeacherSubjectClass.objects.all()
    serializer_class = TeacherSubjectClassSerializer
    permission_classes = [IsAuthenticated, IsSchoolAdmin]
