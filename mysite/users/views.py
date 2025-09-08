from django.shortcuts import render, HttpResponse, redirect
from .forms import AppointmentForm, RegisterForm
from django.contrib import messages
from django.contrib.auth import logout
from .models import Appointment

# Create your views here.

# def register(request):
#     if request.method == "POST":
#         form = RegisterForm(request.POST, request.FILES)
#         if form.is_valid():
#             username = form.cleaned_data.get("username")
#             form.save()
#             messages.success(request, f"Hello {username} Account was created successfully")
#             return HttpResponse("User successfully registered.")
#     form = RegisterForm()
#     return render(request, "users/register.html", {"form":form})


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            user_name = form.cleaned_data.get("username")
            messages.success(request, f"{user_name} Your account has been created! You can log in now.")
            return redirect("login")
    else:
        form = RegisterForm()

    return render(request, "users/register.html", {"form": form})


def custom_logout(request):
    if request.user.is_authenticated:
        username = request.user.username
        logout(request) 
        messages.success(request, f"Goodbye {username}, you have been logged out successfully!")
    else:
        messages.info(request, "You were not logged in.")
    return redirect("login") 




def appointment(request):
    if request.method == "POST":
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.owner_name = request.user
            appointment.save()
            return redirect("index")
    form = AppointmentForm()
    return render(request, "users/appointment.html", {"form":form})



def my_appointments(request):
    # appointments = Appointment.objects.all()
    # return render(request, "users/scheduled_appointment.html", {"appointments":appointments})
    appointments = Appointment.objects.filter(owner_name=request.user)
    return render(request, "users/my_appointments.html", {"appointments": appointments})