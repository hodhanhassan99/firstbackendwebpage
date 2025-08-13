from django.shortcuts import render
from .models import Contact, LoginEntry
from django.shortcuts import redirect


# Create your views here.

def index(request):
    return render(request, 'index.html')

def contact(request):
    return render(request, 'contact.html')
def login(request):
    return render(request, 'login.html')

def contact_view(request):
    if request.method=='POST':
        name=request.POST.get('name')
        email=request.POST.get('email')
        subject=request.POST.get('subject')
        message=request.POST.get('message')

        query=Contact(name=name, email=email, subject=subject, message=message)
        query.save()
        return redirect('/')

    return render(request, 'contact.html')

def LoginEntry_view(request):
    if request.method=='POST':
        name=request.POST.get('name')
        email=request.POST.get('email')
        age=request.POST.get('age')
        bio=request.POST.get('bio')

        query=LoginEntry(name=name, email=email, age=age, bio=bio)
        query.save()
        return redirect('/')

    return render(request, 'login.html')