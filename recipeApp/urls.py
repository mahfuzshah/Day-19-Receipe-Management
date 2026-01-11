from django.contrib import admin
from django.urls import path
from . import views


urlpatterns = [
    path('', views.homePage, name='home'),
    path('recipe', views.recipePage, name='recipe'),
    path('ingredient', views.ingredientPage, name='ingredient'),
    
]
