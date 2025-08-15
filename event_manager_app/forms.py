from django import forms 
from .models import Event
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class EventForm(forms.ModelForm):

    class Meta:

        model = Event
        fields = ['title','date_of_event','time_of_event','description','host_name']

class RegistrationForm(UserCreationForm):

    first_name = forms.CharField(required=True, label='First Name')
    last_name = forms.CharField(required=True, label='Last Name')

    password1 = forms.CharField(widget=forms.PasswordInput, label='Password')
    password2 = forms.CharField(widget=forms.PasswordInput, label='Re-Password')
    class Meta:

        model = User
        fields = ['first_name','last_name','username','password1','password2']
