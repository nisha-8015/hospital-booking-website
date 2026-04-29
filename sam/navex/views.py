from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.contrib import messages
from .forms import AppointmentForm

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("home")
        else:
            messages.error(request, "Invalid username or password")
    return render(request, "login.html")

def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken")
        else:
            User.objects.create_user(username=username, password=password)
            messages.success(request, "Account created successfully! Please log in.")
            return redirect("login")
    return render(request, "register.html")

def home_view(request):
    return render(request, "home.html")
def about(request):
    return render(request,'about.html')
def dept(request):
    return render(request,'dept.html')
def doct(request):
    return render(request,'doc.html')
def con(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        message = request.POST.get("message")

        # You can save to DB, send email, etc.
        print(name, email, phone, message)

        # Redirect to a "thank you" page
        return redirect('contact_success.html')

    return render(request, "contact.html")
def suc(request):
    return render(request,'contact_success.html')


def book_appointment(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'opp.html')  # thank-you page
    else:
        form = AppointmentForm()
    return render(request, 'appointment.html', {'form': form})

def opp(request):
    return render(request,'opp.html')

