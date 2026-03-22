from django.shortcuts import render,redirect
from django.views import View
from jobs.forms import JobForm, LoginForm, SignUpForm
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from jobs.models import Job
from django.http import HttpResponse

class Home(View):
    def get(self, request):
        return render(request, 'home.html')

class Register(View):
    def post(self,request):
        form=SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')

    def get(self, request):
        form=SignUpForm()
        context = {'form':form}
        return render(request, 'register.html', context)

class Login(View):
    def post(self,request):
        form=LoginForm(request.POST)
        if form.is_valid():
            data=form.cleaned_data
            print(data)
            u=data['username']
            p=data['password']
            user=authenticate(username=u,password=p)
            if user:
                login(request,user)
                return redirect('home')
            else:
                messages.error(request,'Username or password is incorrect')
                return redirect('login')
    def get(self,request):
        form=LoginForm()
        context = {'form':form}
        return render(request, 'login.html', context)

class Logout(View):
    def get(self,request):
        logout(request)
        return redirect('login')

class Addjob(View):
    def get(self, request):
        form = JobForm()
        context = {'form': form}
        return render(request, 'addjob.html', context)

    def post(self, request):
        form = JobForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')
        context = {'form': form}
        return render(request, 'addjob.html', context)

class Jobview(View):
    def get(self, request):
        if request.user.is_authenticated and request.user.is_staff:
            d = Job.objects.all()
        else:
            d = Job.objects.filter(isActive=True)
        return render(request, 'view.html', {'d': d})

class Delete(View):
    def get(self, request,i):
        d= Job.objects.get(id=i)
        d.delete()
        return redirect('home')

class Edit(View):
    def post(self, request, i):
        d = Job.objects.get(id=i)
        form = JobForm(request.POST, request.FILES, instance=d)  # ✅
        if form.is_valid():
            form.save()
            return redirect('home')
        context = {'form': form}
        return render(request, 'edit.html', context)

    def get(self, request,i):
        d= Job.objects.get(id=i)
        form=JobForm(instance=d)
        context = {'form':form}
        return render(request, 'edit.html', context)

class Joblist(View):
    def get(self, request):
        if request.user.is_authenticated and request.user.is_staff:
            d = Job.objects.all()
        else:
            d = Job.objects.filter(isActive=True)
        return render(request, 'view.html', {'d': d})