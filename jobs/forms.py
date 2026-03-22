from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from jobs.models import Job
from django import forms

class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username','password1','password2', 'email', 'first_name', 'last_name')

class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = ('companyname', 'jobrole','salary','isActive')



class LoginForm(forms.Form):
    username=forms.CharField(max_length=100)
    password=forms.CharField(widget=forms.PasswordInput)