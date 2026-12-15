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
    author = models.ForeignKey(User, on_delete=models.CASCADE)

    # Connects each blog post to a status
    # Creates a many-to-one relationship
    status = models.ForeignKey("Status", on_delete=models.PROTECT, null=True)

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
        max_length=200, help_text="Write a description about the status."
    )

    # Returns the status name as a readable string
    def __str__(self):
        return self.name


# ---- COMMENT MODEL ----


class Comment(models.Model):

    # Connects the comment to its author
    author = models.ForeignKey(User, on_delete=models.CASCADE)

    # Stores the comment text
    body = models.TextField()

    # Automatically records when the comment was created
    created_on = models.DateTimeField(auto_now_add=True)

    # Creates a many-to-many relationship with Post
    # Django automatically creates a junction table
    # The junction table stores the related IDs
    posts = models.ManyToManyField(Post, related_name="comments")

    # Orders comments from oldest to newest
    class Meta:
        ordering = ["created_on"]

    # Returns a readable representation of the comment
    def __str__(self):
        return f"Comment by {self.author} on {self.created_on:%Y-%m-%d %H:%M}"
