from django import forms
from .models import Barang

class BarangForm(forms.ModelForm):
    class Meta:
        model = Barang
        fields = ['nama_barang', 'jumlah', 'harga']
        widgets = {
            'nama_barang': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Contoh: Laptop Asus'}),
            'jumlah': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Contoh: 10'}),
            'harga': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Contoh: 5000000'}),
        }