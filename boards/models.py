from django.db import models
from django.contrib.auth.models import User

class VisionBoard(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    yearly_goal = models.TextField()
    monthly_goal = models.TextField()
    quote = models.CharField(max_length=255, blank=True)
    image = models.ImageField(upload_to='boards/', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title