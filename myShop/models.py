from django.db import models

class Category(models.Model):
    name = models.CharField("Название категории", max_length=100, unique=True)

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField("Название продукта", max_length=150)
    price = models.PositiveIntegerField("Цена продукта")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products', verbose_name="Категория")
    image = models.ImageField("Изображение", upload_to='products/', blank=True, null=True)

    class Meta:
        verbose_name = "Продукт"
        verbose_name_plural = "Продукты"

    def __str__(self):
        return f"{self.name} ({self.category.name})"
