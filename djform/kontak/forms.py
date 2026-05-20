from django import forms
from django.core.validators import RegexValidator


class KontakForm(forms.Form):

    nama = forms.CharField()

    no_hp = forms.CharField()