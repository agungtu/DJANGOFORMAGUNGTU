from django.shortcuts import render

from django import forms

class KontakForm(forms.Form):
    nama = forms.CharField()
    no_hp = forms.CharField()

def index(request):
    kontak_form = KontakForm()
    context = {
        'Judul': 'Kontak',
        'Heading': 'Formulir Kontak',
        'kontak_form': kontak_form,
    }
    if request.method == 'POST':
        print('data post kontak')
        context['nama'] = request.POST['nama']
        context['no_hp'] = request.POST['no_hp']
    else:
        print('data get kontak')
    return render(request, 'kontak/index.html', context)
