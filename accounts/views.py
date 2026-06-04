from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import RegisterForm

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request,"با موفقیت وارد شدید")
            return redirect("/")  # صفحه بعد از لاگین
        else:
            messages.error(request, "اطلاعات اشتباه است")

    return render(request, "accounts/login.html")


def logout_view(request):
    logout(request)
    messages.success(request,"با موفقیت خارج شدید")
    return redirect("/")





def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()  # User و سپس Profile توسط سیگنال ساخته می‌شود
            login(request, user)  # بلافاصله پس از ثبت‌نام وارد می‌کند
            messages.success(request,'حساب کاربری شما با موفقیت ساخته شد')
            return redirect('/')  # یا به صفحه پروفایل
    else:
        form = RegisterForm()
    return render(request, 'accounts/register.html', {'form': form})