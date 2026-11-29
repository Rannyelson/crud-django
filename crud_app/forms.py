from django import forms
from .models import Category, Product


class BootstrapMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            is_select = isinstance(field.widget, forms.Select)
            field.widget.attrs['class'] = 'form-select' if is_select else 'form-control'

class CategoryForm(BootstrapMixin, forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name']

class ProductForm(BootstrapMixin, forms.ModelForm):
    class Meta:
        model = Product
        fields = '__all__'

class CheckoutForm(BootstrapMixin, forms.Form):
    name = forms.CharField(max_length=100, label='Nome completo')
    address = forms.CharField(
        max_length=200,
        label='Endereço de entrega',
        widget=forms.Textarea(attrs={'rows': 3}),
    )
    payment = forms.ChoiceField(
        label='Forma de pagamento',
        choices=[
            ('pix', 'Pix'),
            ('card', 'Cartão de crédito'),
            ('boleto', 'Boleto'),
        ],
    )