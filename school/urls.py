from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
  path("", views.index, name="index"),
  path("index/", views.dashboard, name="dashboard"),
  path("homepage/", views.dashboard, name="dashboard"),
  

]
