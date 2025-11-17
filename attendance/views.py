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
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import Attendance
from .serializers import AttendanceSerializer


class MyAttendanceView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = Attendance.objects.filter(student=request.user)
        serializer = AttendanceSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["student"] = request.user.id
        serializer = AttendanceSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({"message": "Attendance marked successfully"})
