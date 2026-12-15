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

    title = models.CharField(max_length=128)
    subtitle = models.CharField(max_length=128)
    body = models.TextField()
    created_on = models.DateTimeField(auto_now_add=True)

    # Connects each blog post to a user
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    # Connects each blog post to a status
    # Creates a many-to-one relationship
    status = models.ForeignKey(
        "Status",
        on_delete=models.PROTECT,
        null=True
    )

    # Returns a readable representation of the post
    def __str__(self):
        return f"{self.title} by {self.author}"

    # Returns the URL of the individual post
    def get_absolute_url(self):
        return reverse("post_detail", args=[self.id])


# All changes to the models.py file require a migration to be created and applied to the database


# ---- STATUS MODEL ----

# Defines the available statuses for blog posts
class Status(models.Model):

    # Status name must be unique
    name = models.CharField(max_length=128, unique=True)

    # Provides a description of the status
    description = models.CharField(
        max_length=200,
        help_text="Write a description about the status."
    )

    # Returns the status name as a readable string
    def __str__(self):
        return self.name






