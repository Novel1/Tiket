from django.db import models
from django.contrib.auth import get_user_model
from django.core.validators import MinValueValidator, MaxValueValidator

User = get_user_model()

RATING_CHOICES = [
    (1, 'Очень плохо'),
    (2, 'Плохо'),
    (3, 'Средне'),
    (4, 'Хорошо'),
    (5, 'Отлично'),
]


class TravelEntry(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="travel_entries")
    title = models.CharField(max_length=200, verbose_name="Название поездки")
    description = models.TextField(verbose_name="Описание", blank=True)
    date_start = models.DateField(verbose_name="Дата начала")
    date_end = models.DateField(verbose_name="Дата окончания", blank=True, null=True)
    photo = models.ImageField(upload_to="travels/", verbose_name="Фото", blank=True, null=True)

    location = models.CharField(max_length=255, verbose_name="Местоположение", blank=True)
    cost = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Стоимость", blank=True, null=True)

    rating_mobility = models.PositiveSmallIntegerField(
        verbose_name="Оценка удобства передвижения",
        null=True, blank=True,
        choices=RATING_CHOICES,
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    rating_safety = models.PositiveSmallIntegerField(
        verbose_name="Оценка безопасности",
        null=True, blank=True,
        choices=RATING_CHOICES,
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    rating_crowd = models.PositiveSmallIntegerField(
        verbose_name="Оценка населенности",
        null=True, blank=True,
        choices=RATING_CHOICES,
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    rating_vegetation = models.PositiveSmallIntegerField(
        verbose_name="Оценка растительности",
        null=True, blank=True,
        choices=RATING_CHOICES,
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.user.username})"