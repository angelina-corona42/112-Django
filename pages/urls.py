
from django.urls import path
from .views import HomePageView, AboutPageView, contact_page

urlpatterns = [

    # Class-based views require .as_view()
    path("", HomePageView.as_view(), name="home"),

    path("about/", AboutPageView.as_view(), name="about"),

    # Function-based views do not require .as_view()
    path("contact/", contact_page, name="contact"),

]

# from .views imports from the views.py file located in the same folder

# HomePageView is the class responsible for displaying the homepage

# .as_view() makes a class-based view callable by Django's URL routing system

# name='home' gives the URL a name that can be referenced later

# ---- DJANGO CONTEXT -----

# Context allows us to send data from our views to our templates.

# Context can be represented as a Python dictionary.
# Dictionaries store information using key-value pairs.

# The view prepares the data.
# The context carries the data.
# The template displays the data.

# This will be useful when we start retrieving information
# from a database and displaying it on the website.