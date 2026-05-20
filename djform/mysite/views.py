from django.shortcuts import render

def index(request):

    context = {
        'Judul': 'Home',
        'Heading': 'Django Forms',
    }

    if request.method == 'POST':
        print('data post ')

        print(request.POST)

        context['nama'] = request.POST.get('nama', '')
        context['password'] = request.POST.get('password', '')

    else:
        print('data get')

    return render(request, 'index.html', context)