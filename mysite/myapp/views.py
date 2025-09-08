from django.shortcuts import render, HttpResponse
import os
from django.conf import settings


# Create your views here.

def index(request):
    return render(request, 'myapp/index.html')


def about(request):
    about_file = os.path.join(settings.BASE_DIR, "myapp", "about.txt")  # adjust path if needed
    try:
        with open(about_file, "r") as f:
            about_text = f.read()
    except FileNotFoundError:
        about_text = "About information is not available right now."
    return render(request, "myapp/about.html", {"about_text":about_text})


def contact(request):
    return render(request, "myapp/contact.html")
