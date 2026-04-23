from django.db import models

# Монопроект 
class Monoproject(models.Model):
    # Статус проекта - неактивный, активный, завершенный, архивный
    class Choices(models.TextChoices):
        NOT_ACTIVE = 'not_active', 'В ожидании начала реализации'
        ACTIVE = 'active', 'В процессе реализации'
        COMPLETED = 'completed', 'Реализован'
        ARCHIVED = 'archived', 'Архивный'

    title = models.CharField(max_length=255)

    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)
    # Можно указать дату завершения проекта, если она известна, но не обязательно
    
    # Для себя null=True - чтобы не было ошибки при создании проекта без указания даты завершения
    # blank=True - чтобы в админке не было обязательного поля для заполнения
    completed_at = models.DateField(null=True, blank=True)

    
    # Статус проекта - неактивный ,активный, завершенный, архивный
    status = models.CharField(choices=Choices.choices, default=Choices.NOT_ACTIVE)
    
    # Описание проекта
    description = models.TextField(blank=True)
    
    # Результаты проекта - числовые данные, которые могут быть представлены в виде десятичного числа
    results = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)

# class Project(models.Model):
#     title = models.CharField(max_length=255)
#     description = models.TextField(blank=True)

#     monoproject = models.ForeignKey(Monoproject, on_delete=models.CASCADE, related_name='projects')