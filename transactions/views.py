from django.shortcuts import render
from  .models import TransactionModel
from rest_framework.generics import (ListCreateAPIView,RetrieveUpdateDestroyAPIView)
from .serializers import TransactionSerializer
from rest_framework import permissions
from django.shortcuts import get_object_or_404


class RegisterTransactionView(ListCreateAPIView):
  
  serializer_class = TransactionSerializer
  permission_classes = [permissions.IsAuthenticated]
  def get_queryset(self):
    user = self.request.user
    
    if(user.is_staff or user.is_superuser):
      return TransactionModel.objects.all()
    return TransactionModel.objects.filter(owner = user)
    
  
class Transaction_Detail_view(RetrieveUpdateDestroyAPIView):
  serializer_class = TransactionSerializer
  permission_classes = [permissions.IsAuthenticated]
  def get(self,pk):
    
    

    
      
  

      
  

# Create your views here.
