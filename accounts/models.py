from django.db import models
from accounts.constants import UserType
from django.contrib.auth.models import AbstractUser
import uuid

class auth(AbstractUser):
    id = models.UUIDField(primary_key=True)
    name = models.CharField(max_length=150,blank=True,null=True)
    email = models.EmailField(unique = True,blank=True,null=True)
    role = models.CharField(choices=UserType,max_length=10,blank=True,null=True)
    phone = models.CharField(max_length=15 ,blank=True,null=True)
    is_verified = models.BoolenField(default=False,blank=True,null=True)
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']
    