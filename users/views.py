from django.shortcuts import render
from rest_framework.generics import (ListAPIView,CreateAPIView)
from .models import CustomUser
from .serializers import UserSerializer
from rest_framework import permissions

# Create your views here.
class RegisterUserview(CreateAPIView):
  queryset = CustomUser.objects.all()
  serializer_class = UserSerializer
  

  
class GetUser(ListAPIView):

  serializer_class = UserSerializer
  permission_classes = [permissions.IsAuthenticated]
  def get_queryset(self):
     user = self.request.user
     if(user.is_staff or user.is_superuser):
       return CustomUser.objects.all().exclude(id=self.request.user.id)
     return CustomUser.objects.filter(id = user.id)

