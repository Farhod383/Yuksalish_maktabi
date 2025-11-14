from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from users.permissions import IsTeacher, IsParent
from .models import CoinTransaction
from .serializers import CoinTransactionSerializer


class CoinTransactionCreateView(generics.CreateAPIView):
    queryset = CoinTransaction.objects.all()
    serializer_class = CoinTransactionSerializer
    permission_classes = [IsAuthenticated, IsTeacher]
class ParentCoinListView(generics.ListAPIView):
    serializer_class = CoinTransactionSerializer
    permission_classes = [IsAuthenticated, IsParent]

def get_queryset(self):
    parent = self.request.user
    return CoinTransaction.objects.filter(student__parent=parent)
from rest_framework.views import APIView
from rest_framework.response import Response

class StudentCoinBalanceView(APIView):
    permission_classes = [IsAuthenticated]

def get(self, request, student_id):
    transactions = CoinTransaction.objects.filter(student_id=student_id)
    balance = sum(t.amount for t in transactions)
    return Response({"balance": balance})
