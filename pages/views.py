
from django.views.generic import TemplateView
from django.shortcuts import HttpResponse, render


# CLASS-BASED VIEWS

# Inheritance (Object-Oriented Programming)
class HomePageView(TemplateView):
    template_name = "pagesTemplates/home.html"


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
        "name": "Luis",
        "address": "Something 444, CA",
        "email": "lrenteria@sdgku.edu"
    }

    # Sends the request, template, and context to Django.
    return render(
        request,
        "pagesTemplates/contact.html",
        contact_info
    )



