from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    full_name = models.CharField("ФИО", max_length=255)
    personal_data_consent = models.BooleanField("Согласие на обработку ПД", default=False)

    def __str__(self):
        return f"{self.full_name} ({self.username})"


class Category(models.Model):
    name = models.CharField("Название категории", max_length=100)

    def __str__(self):
        return self.name

class Application(models.Model):
    STATUS_CHOICES = [
        ('new', 'Новая'),
        ('in_progress', 'Принято в работу'),
        ('completed', 'Выполнено'),
    ]

    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, verbose_name="Пользователь")
    title = models.CharField("Название", max_length=200)
    description = models.TextField("Описание")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="Категория")
    photo = models.ImageField("Фото помещения/план", upload_to='applications/')
    design_image = models.ImageField("Готовый дизайн", upload_to='designs/', blank=True, null=True)
    comment = models.TextField("Комментарий администратора", blank=True, null=True)
    status = models.CharField("Статус", max_length=20, choices=STATUS_CHOICES, default='new')
    created_at = models.DateTimeField("Дата создания", auto_now_add=True)

    def __str__(self):
        return self.title