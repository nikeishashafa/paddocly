from django.shortcuts import render
from django.contrib.auth.models import User
from django.contrib import messages
from django.shortcuts import redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import QuizResult, Driver
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from .forms import DriverForm

def home(request):
    return render(request, 'main/home.html')

def drivers(request):
    drivers = Driver.objects.all()
    return render(request, 'main/drivers.html', {'drivers': drivers})

def teams(request):
    return render(request, 'main/teams.html')

def races(request):
    return render(request, 'main/races.html')

def standings(request):
    return render(request, 'main/standings.html')

@login_required(login_url='login')
def quiz(request):
    return render(request, 'main/quiz.html')
@login_required(login_url='login')
@require_POST
def save_quiz_result(request):
    score = request.POST.get('score')
    total_questions = request.POST.get('total_questions', 10)

    if score is None:
        return JsonResponse({'status': 'error'}, status=400)

    result = QuizResult.objects.create(
        user=request.user,
        score=int(score),
        total_questions=int(total_questions)
    )

    return JsonResponse({
        'status': 'success',
        'score': result.score
    })

def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        if password1 != password2:
            messages.error(request, 'Password tidak cocok!')
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username sudah digunakan!')
            return redirect('register')

        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email sudah terdaftar!')
            return redirect('register')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password1
        )

        messages.success(request, 'Akun berhasil dibuat! Silakan login.')
        return redirect('login')

    return render(request, 'main/register.html')

def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            messages.success(request, 'Login berhasil! Selamat datang di Paddocly.')
            return redirect('home')
        else:
            messages.error(request, 'Username atau password salah!')
            return redirect('login')

    return render(request, 'main/login.html')

def user_logout(request):
    logout(request)
    messages.success(request, 'Kamu berhasil logout.')
    return redirect('home')

@login_required(login_url='login')
def quiz_history(request):
    results = QuizResult.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(request, 'main/quiz_history.html', {
        'results': results
    })

@login_required(login_url='login')
def dashboard(request):
    results = QuizResult.objects.filter(user=request.user)

    total_quiz = results.count()

    best_score = results.order_by('-score').values_list(
        'score', flat=True
    ).first() or 0

    average_score = round(
        sum(result.score for result in results) / total_quiz
    ) if total_quiz > 0 else 0

    return render(request, 'main/dashboard.html', {
        'total_quiz': total_quiz,
        'best_score': best_score,
        'average_score': average_score,
    })

@login_required(login_url='login')
def profile(request):
    return render(request, 'main/profile.html')

def staff_required(user):
    return user.is_authenticated and user.is_staff

@login_required(login_url='login')
@user_passes_test(staff_required, login_url='login')
def driver_list(request):
    drivers = Driver.objects.all()
    return render(request, 'main/driver_list.html', {
        'drivers': drivers
    })

@login_required(login_url='login')
@user_passes_test(staff_required, login_url='login')
def driver_create(request):
    if request.method == 'POST':
        form = DriverForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('driver_list')
    else:
        form = DriverForm()

    return render(request, 'main/driver_form.html', {
        'form': form,
        'title': 'Add New Driver'
    })

@login_required(login_url='login')
@user_passes_test(staff_required, login_url='login')
def driver_update(request, pk):
    driver = get_object_or_404(Driver, pk=pk)

    if request.method == 'POST':
        form = DriverForm(request.POST, instance=driver)
        if form.is_valid():
            form.save()
            return redirect('driver_list')
    else:
        form = DriverForm(instance=driver)

    return render(request, 'main/driver_form.html', {
        'form': form,
        'title': 'Edit Driver'
    })

@login_required(login_url='login')
@user_passes_test(staff_required, login_url='login')
def driver_delete(request, pk):
    driver = get_object_or_404(Driver, pk=pk)

    if request.method == 'POST':
        driver.delete()
        return redirect('driver_list')

    return render(request, 'main/driver_confirm_delete.html', {
        'driver': driver
    })
