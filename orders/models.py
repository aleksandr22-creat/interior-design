from django.db import models


class Category(models.Model):
    """Категория заявки (например: Квартира, Офис, Дом)."""
    name = models.CharField('Название', max_length=100, unique=True)

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'

    def __str__(self):
        return self.name


class Order(models.Model):
    """Заявка на разработку дизайна интерьера помещения."""

    STATUSES = [
        ('new', 'Новая'),
        ('in_work', 'Принято в работу'),
        ('done', 'Выполнено'),
    ]

    user = models.ForeignKey(
        'auth.User', on_delete=models.CASCADE, verbose_name='Пользователь')
    category = models.ForeignKey(
        Category, on_delete=models.SET_NULL, null=True, blank=True,
        verbose_name='Категория')
    title = models.CharField('Название помещения', max_length=200)
    description = models.TextField('Описание')
    status = models.CharField('Статус', max_length=20, choices=STATUSES, default='new')
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)

    class Meta:
        verbose_name = 'Заявка'
        verbose_name_plural = 'Заявки'

    def __str__(self):
        return self.title
