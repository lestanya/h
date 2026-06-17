from django import forms
from .models import Tovar, Order

class TovarForm(forms.ModelForm):
    class Meta:
        model = Tovar
        fields = [
            'articul', 'name', 'metric', 'price', 'provider',
            'manufactirer', 'category', 'discount', 'quantity',
            'description', 'photo'
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
            'photo': forms.FileInput(),
        }
        labels = {
            'articul': 'Артикул',
            'name': 'Наименование',
            'metric': 'Единица измерения',
            'price': 'Цена',
            'provider': 'Поставщик',
            'manufactirer': 'Производитель',
            'category': 'Категория',
            'discount': 'Скидка (%)',
            'quantity': 'Количество на складе',
            'description': 'Описание',
            'photo': 'Фото',
        }

    def clean_price(self):
        price = self.cleaned_data.get('price')
        if price is not None and price < 0:
            raise forms.ValidationError('Цена не может быть отрицательной.')
        return price

    def clean_quantity(self):
        quantity = self.cleaned_data.get('quantity')
        if quantity is not None and quantity < 0:
            raise forms.ValidationError('Количество не может быть отрицательным.')
        return quantity

    def clean_discount(self):
        discount = self.cleaned_data.get('discount')
        if discount is not None and (discount < 0 or discount > 100):
            raise forms.ValidationError('Скидка должна быть от 0 до 100%.')
        return discount


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = [
            'order_date', 'delivery_date', 'pickup_adress',
            'client_fio', 'special_code', 'status'
        ]
        # Исключаем поле id, оно автоинкрементное
        widgets = {
            'order_date': forms.DateInput(attrs={'type': 'date'}),
            'delivery_date': forms.DateInput(attrs={'type': 'date'}),
            'pickup_adress': forms.Select(),
            'client_fio': forms.Select(),
            'status': forms.Select(),
            'special_code': forms.NumberInput(),
        }
        labels = {
            'order_date': 'Дата заказа',
            'delivery_date': 'Дата доставки',
            'pickup_adress': 'Пункт выдачи',
            'client_fio': 'Клиент',
            'special_code': 'Код получения',
            'status': 'Статус',
        }

    def clean_special_code(self):
        code = self.cleaned_data.get('special_code')
        if code is not None and code <= 0:
            raise forms.ValidationError('Код получения должен быть положительным числом.')
        return code