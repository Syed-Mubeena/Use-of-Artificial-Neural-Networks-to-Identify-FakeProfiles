"""FakeProfile URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/2.2/topics/http/urls/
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
from django.urls import path, include
from Profile import views

urlpatterns = [
    path('admin/', admin.site.urls),
    # path('', include('Profile.urls')),
    path("index", views.index, name="index"),
	       path("Admin", views.Admin, name="Admin"),
	       path("AdminLogin", views.AdminLogin, name="AdminLogin"),
	       path("GenerateModel", views.GenerateModel, name="GenerateModel"),
	       path("ViewTrain", views.ViewTrain, name="ViewTrain"),
	       path("User.html", views.User, name="User"),
	       path("UserCheck", views.UserCheck, name="UserCheck"),
]
