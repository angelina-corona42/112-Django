from django.views.generic import TemplateView
from django.shortcuts import HttpResponse, render


# CLASS-BASED VIEWS / Inheritance (Object-Oriented Programming)

# Inheritance (Object-Oriented Programming)
class HomePageView(TemplateView):
    template_name = "pagesTemplates/home.html"

    def get_context_data(self, **kwargs): #Kwargs (Keyword Arguments) allows us to pass a variable number of keyword arguments to a function.
        context = super().get_context_data(**kwargs) # Gathering the context data from the parent class (TemplateView)
        context["name"] = "Luis Renteria"
        context["email"] = "lrenteria@sdgku.edu"
        context["address"] = "Something 444, CA"
        print(context)
        return context

    # ----  Example args/kwargs usage: -------

    # *args (Arguments) Can add as many arguments as you want and will put them in a tuple)

    # def print_values(*args): 
    # print_values(1, 2, 3, 4, 5)
     
    #def print_values(**kwargs): (Can add as many keyword arguments as you want and will put them in a dictionary)
    # kwargs = {"name": "Luis", "age": 30, "city": "San Diego"} (you have to pass the dictionary as keyword arguments)
    #print_values(name="Luis", age=30, city="San Diego")

# Assignment 1 - About Me Page
class AboutPageView(TemplateView):
    template_name = "pagesTemplates/about.html"


# FUNCTION-BASED VIEW

def contact_page(request):

    # Returns a simple HTTP response.
    # return HttpResponse("Hello World from a FBV")

    # Displays the request information in the terminal.
    # print(request.__dict__)

    # Creates a dictionary containing contact information.
    contact_info = {
        "name": "Angelina Corona",
        "address": "San Diego, California",
        "email": "angelina.corona92801@gmail.com"
    }

    # Sends the request, template, and context to Django.
    return render(
        request,
        "pagesTemplates/contact.html",
        contact_info
    )


# ---- DJANGO CONTEXT -----

# Context allows us to send data from our views to our templates.

# Context can be represented as a Python dictionary.
# Dictionaries store information using key-value pairs.

# The view prepares the data.
# The context carries the data.
# The template displays the data.

# This will be useful when we start retrieving information
# from a database and displaying it on the website.
