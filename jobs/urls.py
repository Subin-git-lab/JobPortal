"""
URL configuration for jobportal project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from jobs import views

urlpatterns = [
    path('',views.Home.as_view(),name='home'),
    path('register/',views.Register.as_view(),name='register'),
    path('login/',views.Login.as_view(),name='login'),
    path('logout/',views.Logout.as_view(),name='logout'),

    path('list/', views.Joblist.as_view(), name='list'),

    path('jobview/<int:i>/', views.Jobview.as_view(), name='jobview'),
    path('addjob/', views.Addjob.as_view(), name='addjob'),

    path('edit/<int:i>/', views.Edit.as_view(), name='edit'),
    path('delete/<int:i>/', views.Delete.as_view(), name='delete'),


]
