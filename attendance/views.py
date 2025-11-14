from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from users.permissions import IsTeacher
from .models import Attendance
from .serializers import AttendanceSerializer
from users.permissions import IsParent

class AttendanceCreateView(generics.CreateAPIView):
    queryset = Attendance.objects.all()
    serializer_class = AttendanceSerializer
    permission_classes = [IsAuthenticated, IsTeacher]


class ParentAttendanceListView(generics.ListAPIView):
    serializer_class = AttendanceSerializer
    permission_classes = [IsAuthenticated, IsParent]

    def get_queryset(self):
        parent = self.request.user
        return Attendance.objects.filter(student__parent=parent)
