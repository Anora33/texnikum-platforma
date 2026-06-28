from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.http import HttpResponse
from .models import Kasb, Texnikum, AmaliyIsh
from .forms import StudentRegistrationForm, EmployerRegistrationForm, AmaliyIshForm

def home(request):
    kasblar = Kasb.objects.all()
    texnikumlar = Texnikum.objects.all()
    so_nggi_ishlar = AmaliyIsh.objects.all().order_by('-yaratilgan_sana')[:6]
    
    context = {
        'kasblar': kasblar,
        'texnikumlar': texnikumlar,
        'so_nggi_ishlar': so_nggi_ishlar,
        'kasb_soni': kasblar.count(),
        'texnikum_soni': texnikumlar.count(),
    }
    return render(request, 'core/home.html', context)

def student_register(request):
    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Tabriklaymiz! Siz muvaffaqiyatli ro'yxatdan o'tdingiz!")
            return redirect('home')
    else:
        form = StudentRegistrationForm()
    return render(request, 'core/student_register.html', {'form': form})

def employer_register(request):
    if request.method == 'POST':
        form = EmployerRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Tabriklaymiz! Kompaniyangiz ro'yxatdan o'tdi!")
            return redirect('home')
    else:
        form = EmployerRegistrationForm()
    return render(request, 'core/employer_register.html', {'form': form})

class CustomLoginView(LoginView):
    template_name = 'core/login.html'

@login_required
def add_work(request):
    if not hasattr(request.user, 'student'):
        messages.error(request, "Faqat o'quvchilar ish yuklay oladi!")
        return redirect('home')
    
    if request.method == 'POST':
        form = AmaliyIshForm(request.POST, request.FILES)
        if form.is_valid():
            work = form.save(commit=False)
            work.student = request.user.student
            work.save()
            messages.success(request, "Amaliy ishingiz muvaffaqiyatli yuklandi!")
            return redirect('my_works')
    else:
        form = AmaliyIshForm()
    return render(request, 'core/add_work.html', {'form': form})

@login_required
def my_works(request):
    if not hasattr(request.user, 'student'):
        return redirect('home')
    works = AmaliyIsh.objects.filter(student=request.user.student).order_by('-yaratilgan_sana')
    return render(request, 'core/my_works.html', {'works': works})

def works_list(request):
    kasb_id = request.GET.get('kasb')
    if kasb_id:
        works = AmaliyIsh.objects.filter(student__kasb_id=kasb_id).order_by('-yaratilgan_sana')
    else:
        works = AmaliyIsh.objects.all().order_by('-yaratilgan_sana')
    kasblar = Kasb.objects.all()
    return render(request, 'core/works_list.html', {'works': works, 'kasblar': kasblar})

def work_detail(request, work_id):
    from django.shortcuts import get_object_or_404
    work = get_object_or_404(AmaliyIsh, id=work_id)
    work.korishlar_soni += 1
    work.save()
    
    baholar = work.baholar.all()
    avg_ball = 0
    if baholar:
        avg_ball = sum(b.ball for b in baholar) / len(baholar)
    
    context = {
        'work': work,
        'baholar': baholar,
        'avg_ball': avg_ball,
    }
    return render(request, 'core/work_detail.html', context)