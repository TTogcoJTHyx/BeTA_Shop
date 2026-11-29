from django.db import models

class Product(models.Model):
    class Category(models.TextChoices):
        FRUITS = 'fruits', 'Фрукти'
        VEGETABLES = 'vegetables', 'Овочі'

    slug = models.SlugField(unique=True)
    name = models.CharField(max_length=120)
    mini_description = models.TextField(blank=True)
    description = models.TextField(blank=True)
    image_filename = models.CharField(max_length=150)
    category = models.CharField(max_length=20, choices=Category.choices)

    def __str__(self):
        return self.name
