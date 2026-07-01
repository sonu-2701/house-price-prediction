from django.db import models
from django.contrib.auth.models import User

class Prediction(models.Model):
    MODEL_CHOICES = [
        ('lr', 'Linear Regression'),
        ('rf', 'Random Forest'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    area = models.FloatField()
    bedrooms = models.IntegerField()
    bathrooms = models.IntegerField()
    floors = models.IntegerField()
    parking = models.BooleanField()   # True/False
    age = models.IntegerField()
    location = models.IntegerField()  # 0=rural, 1=suburban, 2=urban

    predicted_price = models.FloatField()
    model_used = models.CharField(max_length=10, choices=MODEL_CHOICES)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - ₹{self.predicted_price}"
