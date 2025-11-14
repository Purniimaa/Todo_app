from django.db import models
from django.contrib.auth.models import User

class TODO(models.Model):
    srno = models.AutoField(primary_key=True, auto_created=True)
    title = models.CharField(max_length=50)
    date = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    PRIORITY_CHOICES = [
        ('high', 'High'),
        ('medium', 'Medium'),
        ('low', 'Low'),
    ]
    priority= models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='low')
    completed = models.BooleanField(default=False) 

    def __str__(self):
        return f"{self.title} ({self.priority})"
