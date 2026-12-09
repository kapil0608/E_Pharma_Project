
from django.db import models
from django.contrib.auth.models import User
from medicines.models import Medicine

# Create your models here.

class CartItem(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)

    def total_price(self):
        return self.quantity * self.medicine.price

    def __str__(self):
        return f"{self.user.username} - {self.medicine.name}"