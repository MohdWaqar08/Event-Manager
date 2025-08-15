from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from .models import *
from . forms import EventForm,RegistrationForm
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required


# Create your views here.

# CRUD functionality
def intro_view(request):
    
    return render(request,'event_manager_app/introduction_page.html')

@login_required(login_url="/login-page/")
def add_event(request):
   
    if request.method == 'POST':
        form = EventForm(request.POST)
        if form.is_valid():
            event = form.save(commit=False)
            event.user = request.user
            event.save()
            return redirect('view-page')
    else:
        form = EventForm()
    
    context = {'form':form}
    return render(request,'event_manager_app/add_event_page.html',context)

@login_required(login_url="/login-page/")
def view_event(request):

    event = Event.objects.filter(user = request.user)
    context = {'event':event}
    return render(request,'event_manager_app/view_event.html',context)

@login_required(login_url="/login-page/")
def update_event(request,id):
    event = get_object_or_404(Event, id  = id,user = request.user)

    if request.method == 'POST':
        form = EventForm(request.POST, instance=event)
        if form.is_valid():
            form.save()
            return redirect('view-page')
    else:
        form = EventForm(instance=event)
    
    context = {'form':form}
    return render(request,'event_manager_app/update_event.html',context)
            
@login_required(login_url="/login-page/")
def delete_event(request,id):
    event = get_object_or_404(Event,id=id,user = request.user)
    event.delete()
    return redirect('view-page')


# Auth 

def register_view(request):
    
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login_page')
    else:
        form = RegistrationForm()


    return render(request,'event_manager_app/register_to_event.html',{'form':form})


def login_view(request):
    
    if request.method == 'POST':
        data = request.POST
        username = data.get('username')
        password = data.get('password')

        user = authenticate(username=username,password = password)

        if user is not None:
            login(request, user)
            return redirect("add-page")
        else:
            messages.error(request,'Invalid Password or Username')
            return redirect('login-page')

    
    return render(request,'event_manager_app/login_to_event.html')

@login_required(login_url="/login-page/")
def logout_view(request):
    logout(request)
    return redirect('intro-page')