# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class Expense(models.Model):
    CATEGORY_CHOICES = [
        ('Food', 'Food'),
        ('Travel', 'Travel'),
        ('Bills', 'Bills'),
        ('Makeup','Makeup'),
        ('Treat','Treat'),
        ('Party','Party'),
        ('Marriage','Marriage'),
        ('Others', 'Others'),

    ]

    user        = models.ForeignKey(User, on_delete=models.CASCADE)
    category    = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    amount      = models.DecimalField(max_digits=10, decimal_places=2)
    date        = models.DateField()
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.category} - {self.amount}"
