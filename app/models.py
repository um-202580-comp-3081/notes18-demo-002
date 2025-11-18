from django.db import models
from django.core.validators import MaxLengthValidator


# Create your models here.
class Coffee(models.Model):
    name = models.CharField(unique=True, validators=[MaxLengthValidator(10)])
    price = models.DecimalField(max_digits=5, decimal_places=2)
    description = models.TextField(max_length=500, blank=True)
