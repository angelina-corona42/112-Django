
from django.urls import path
from .views import HomePageView, AboutPageView

urlpatterns = [
    # Home Page
    path('', HomePageView.as_view(), name='home'),

    # About Page
    path('about/', AboutPageView.as_view(), name='about'),
]


# from .views imports from the views.py file located in the same folder

# HomePageView is the class responsible for displaying the homepage

# .as_view() makes a class-based view callable by Django's URL routing system

# name='home' gives the URL a name that can be referenced later