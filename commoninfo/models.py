from django.db import models
from django.contrib.auth.models import User

class UserInfo(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    uniqueID = models.CharField(max_length=100, unique=True)
    dateOfBirth = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name} - {self.uniqueID}"
    
    class Meta:
        verbose_name_plural = "User Info"
