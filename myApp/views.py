from django.shortcuts import render, redirect
from .models import *
# Create your views here.

def home(request):
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        phone_number = request.POST.get('phone_number')
        message = request.POST.get('message')

        # Save data
        contact = Contact(
            full_name=full_name,
            email=email,
            phone_number=phone_number,
            message=message
        )
        contact.save()

        return redirect('home')  # redirect after saving

    context = {}
    return render(request, "home.html", context)

def allon6(request):
    context = {}

    
    return render(request,"allon6.html",context)



def allon4(request):
    context = {}

    
    return render(request,"allon4.html",context)


def hollywoodsmile(request):
    context = {}

    
    return render(request,"hollywoodsmile.html",context)

def dentalaligners(request):
    context = {}

    
    return render(request,"dentalaligners.html",context)



def about(request):
    context = {}

    
    return render(request,"aboutus.html",context)




def contact(request):
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        phone_number = request.POST.get('phone_number')
        message = request.POST.get('message')

        # Save data
        contact = Contact(
            full_name=full_name,
            email=email,
            phone_number=phone_number,
            message=message
        )
        contact.save()

        return redirect('contact')  # redirect after saving

    context = {}
    return render(request, "contact.html", context)


