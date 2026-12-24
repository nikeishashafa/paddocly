from django.db import models
from django.contrib.auth.models import User


class QuizResult(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    score = models.IntegerField()
    total_questions = models.IntegerField(default=10)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.score}"

# Create your models here.
class Driver(models.Model):
    name = models.CharField(max_length=100)
    number = models.IntegerField(unique=True)
    team = models.CharField(max_length=100)
    nationality = models.CharField(max_length=100)
    world_championships = models.IntegerField(default=0)
    image = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return self.name