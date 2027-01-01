from django.db import models

from catalog.models import Category


class Product(models.Model):
    name = models.CharField(max_length=100, db_index=False)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
