from django.db import models 

class UserType(models.TextChoices):
    PATIENT = 'PATIENT', 'patient'
    DOCTOR = 'DOCTOR', 'doctor'
    ADMIN = 'ADMIN', 'Admin'
