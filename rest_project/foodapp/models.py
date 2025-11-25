from django.db import models

class Order(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('completed','Completed'),
        ('cancelled','Cancelled'),
    )
    dish_name = models.CharField(max_length=100)
    customer_name = models.CharField(max_length=100, default="Guest")
    phone = models.CharField(max_length=15)
    quantity = models.PositiveIntegerField(default=1)
    price = models.FloatField()
    total = models.FloatField()
    order_time = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')

    def __str__(self):
        return f"{self.customer_name} ordered {self.dish_name}"
