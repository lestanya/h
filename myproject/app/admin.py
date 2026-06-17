from django.contrib import admin
from .models import UserCas, PickupPoints, Order, OrderArticul, Tovar


admin.site.register(UserCas)
admin.site.register(Tovar)
admin.site.register(PickupPoints)
admin.site.register(Order)
admin.site.register(OrderArticul)
# Register your models here.
