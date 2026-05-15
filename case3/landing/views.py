from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import UserNameForm
from .models import UserName

def index(request):
    last_user = None
    form = UserNameForm()

    if request.method == 'POST':
        form = UserNameForm(request.POST)
        if form.is_valid():
            # Сохраняем имя в базу данных
            user_name = form.save()
            last_user = user_name
            messages.success(request, f'Привет, {user_name.name}!')
            return redirect('index')

        messages.error(request, 'Форма заполнена неправильно')
    else:
        last_user = UserName.objects.first()

    return render(request, 'landing/index.html', {
        'form': form,
        'last_user': last_user,
    })
