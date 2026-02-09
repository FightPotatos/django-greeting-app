from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import NameForm
from .models import UserName

def home_view(request):
    # Получаем последние 10 имён для отображения
    recent_names = UserName.objects.order_by('-created_at')[:10]
    total_users = UserName.objects.count()
    
    if request.method == 'POST':
        form = NameForm(request.POST)
        if form.is_valid():
            form.save()
            user_name = form.cleaned_data['name']
            messages.success(request, f'Привет, {user_name}! Ваше имя сохранено.')
            return redirect('home')
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме.')
    else:
        form = NameForm()
    
    return render(request, 'greeting_app/home.html', {
        'form': form,
        'recent_names': recent_names,
        'total_users': total_users,
    })