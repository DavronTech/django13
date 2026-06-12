from django import forms
from .models import Ot, Mebel



class OtForm(forms.ModelForm):
    class Meta:
        model = Ot
        fields = ['name', 'age', 'color']


class MebelForm(forms.ModelForm):
    class Meta:
        model = Mebel
        fields = ['name', 'price', 'description']