from django.db import models
from django.contrib.auth.models import AbstractUser


class UserCas(AbstractUser):
    ROLE = [
        ('guest', 'Гость'),
        ('client', 'Авторизованный клиент'),
        ('manager','Менеджер'),
        ('admin', 'Администратор'),
    ]

    fio = models.CharField(blank=True, null=True, default='guest')
    role = models.CharField(choices=ROLE)


    #-------------------------
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='users_groups',  # уникальное имя
        blank=True
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='users_permissions',  # уникальное имя
        blank=True
    )

    #-------------------------

class Tovar(models.Model):
    articul = models.CharField(verbose_name='Артикул')
    name = models.CharField(verbose_name='Наименование товара')
    metric = models.CharField(verbose_name='Единица измерения')
    price = models.FloatField(verbose_name='Цена')
    provider = models.CharField(verbose_name='Поставщик')
    manufactirer = models.CharField(verbose_name='Производитель')
    category = models.CharField(verbose_name='Категория')
    discount = models.FloatField(verbose_name='Скидка')
    quantity = models.IntegerField(verbose_name='Количество на складе')
    description = models.CharField(verbose_name='Описание товара')
    photo = models.FileField(verbose_name='Фото товара', upload_to='prosucts/')

    def __str__(self):
        return self.name
    
class PickupPoints(models.Model):
    id = models.AutoField(primary_key=True)
    adress = models.CharField(verbose_name='Адрес пункта выдачи')






class Order(models.Model):
    STATUS = [
        ('new', 'Новый'),
        ('complete', 'Завершен'),
    ]
    id = models.AutoField(primary_key=True, verbose_name='Номер заказа')
    order_date = models.DateField(verbose_name='Дата Заказа')
    delivery_date = models.DateField(verbose_name='Дата доставки')
    pickup_adress = models.ForeignKey(PickupPoints, on_delete=models.CASCADE)
    client_fio = models.ForeignKey(UserCas, on_delete=models.CASCADE)
    special_code = models.CharField(verbose_name='Специальный код')
    status = models.CharField(verbose_name='Статутс заказа', choices=STATUS)

class OrderArticul(models.Model):
    order_id = models.ForeignKey(Order, on_delete=models.CASCADE)
    products = models.ForeignKey(Tovar, on_delete=models.RESTRICT)
    quantity = models.IntegerField()
