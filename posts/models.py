from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse

# Create your models here.
# Structured Query Language (SQL) is used to interact with the database
# CREATE TABLE expense(
#     id INTEGER PRIMARY KEY AUTO_INCREMENT,
#     name VARCHAR(255),
#     ...
# );

# ---- Django Model Fields ----

class Post(models.Model):
    title = models.CharField(max_length=128) #Strings
    subtitle = models.CharField(max_length=128) 
    body = models.TextField() #Large strings
    created_on = models.DateTimeField(auto_now_add=True) #Date and time: MM/DD/YYYY HH:MM
    author = models.ForeignKey( # Creating a relation to another table
        User,
        on_delete=models.CASCADE, # If the user is deleted, delete all their posts 
    )


    def __str__(self): # To Strig Method --> "Hello World by admin"
        return f"{self.title} by {self.author}"


    def get_absolute_url(self):
        return reverse("post_detail", args=[self.id])


# All changes to the models.py file require a migration to be created and applied to the database







