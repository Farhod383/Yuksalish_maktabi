from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from users.permissions import IsTeacher, IsParent
from .models import Grade
from .serializers import GradeSerializer


class GradeCreateView(generics.CreateAPIView):
    queryset = Grade.objects.all()
    serializer_class = GradeSerializer
    permission_classes = [IsAuthenticated, IsTeacher]

class ParentGradeListView(generics.ListAPIView):
    serializer_class = GradeSerializer
    permission_classes = [IsAuthenticated, IsParent]

def get_queryset(self):
    parent = self.request.user
    return Grade.objects.filter(student__parent=parent)
