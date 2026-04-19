from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import View
from django.contrib import messages
from .forms import RegisterForm


#  Register View
def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()  # uses hashed password
            login(request, user)
            return redirect('home')
    else:
        form = RegisterForm()

    return render(request, "myapp/register.html", {"form": form})


#  Login View
def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            next_url = request.POST.get('next') or request.GET.get('next') or 'home'
            return redirect(next_url)
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "myapp/login.html")


#  Logout View
@login_required
def logout_view(request):
    logout(request)
    return redirect('login')


#  Home View
@login_required
def home_view(request):
    return render(request, "myapp/home.html")  # fixed space issue


#  Protected Class-Based View
class ProtectedView(LoginRequiredMixin, View):
    login_url = '/login/'
    redirect_field_name = 'next'

    def get(self, request):
        return render(request, 'myapp/protected.html')