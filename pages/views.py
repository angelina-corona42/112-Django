from django.views.generic import TemplateView

# Home Page View
class HomePageView(TemplateView):
    template_name = "pagesTemplates/home.html"


# About Page View
class AboutPageView(TemplateView):
    template_name = "pagesTemplates/about.html"