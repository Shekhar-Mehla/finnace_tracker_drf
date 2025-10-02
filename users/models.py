from django.db import models
from django.contrib.auth.models import AbstractUser

from .manager import CustomMnager

# Create your models here.
class CustomUser(AbstractUser):
  username = None 
  email = models.EmailField(unique = True)
  name =models.CharField( max_length=50)
  address = models.CharField( )
  is_active = models.BooleanField(default=False)
  is_staff = models.BooleanField(default=False)
  is_superuser = models.BooleanField(default=False)
  objects = CustomMnager()
  REQUIRED_FIELDS = ["name","password"]
  USERNAME_FIELD = "email"
  def __str__(self):
    return self.name
  

class Profile(models.Model):
  name =models.OneToOneField(to=CustomUser,on_delete=models.CASCADE)
  bio = models.CharField(max_length=50 )

  def __str__(self):
    return self.name
  
  