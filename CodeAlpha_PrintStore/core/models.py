from django.db import models
from django.contrib.auth.models import User

class Print(models.Model):
    name = models.CharField(max_length=80, unique=True)
    price = models.PositiveIntegerField()
    description = models.TextField()
    art = models.PositiveSmallIntegerField()


class Order(models.Model):
    buyer = models.ForeignKey(User, on_delete=models.CASCADE)
    created = models.DateTimeField(auto_now_add=True)
    total = models.PositiveIntegerField()


class Line(models.Model):
    order = models.ForeignKey(Order, related_name='lines', on_delete=models.CASCADE)
    product = models.ForeignKey(Print, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField()
    price = models.PositiveIntegerField()
