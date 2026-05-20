# store/models.py
import datetime
from django.db import models
from django.utils import timezone

class Category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name

class Medicine(models.Model):
    name = models.CharField(max_length=200)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    generic_name = models.CharField(max_length=200, help_text="Chemical Composition")
    manufacturer = models.CharField(max_length=150)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock_quantity = models.PositiveIntegerField(default=0)
    expiry_date = models.DateField(default=datetime.date.today)  # <-- Added Field
    requires_prescription = models.BooleanField(default=False)
    description = models.TextField()

    def __str__(self):
        return self.name

    @property
    def is_near_expiry(self):
        """Returns true if item is expiring within the next 90 days"""
        if self.expiry_date:
            time_remaining = self.expiry_date - datetime.date.today()
            return 0 <= time_remaining.days <= 90
        return False