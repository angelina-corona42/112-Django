# Steps to create a Django Project

1. Create a folder for the new project
2. Open VS Code and a terminal at that project (or any other IDE)
3. Create the virtual environment
    - Mac: python3 -m venv venv (Last parameter is optional, not mandatory to call it 'venv')
    - Windows: python -m venv venv
4. Activate the venv
    - Mac: source venv/bin/activate
    - Windows: .\venv\Scripts\activate
5. Install the required dependencies
    - Both OS: pip install django (pip3 if you're on a MAC)
6. Generate a requirements.txt file
    - Both OS: pip freeze > requirements.txt (pip3 if you're on a MAC)
7. Create the django project (One time only command)
    - Both OS: django-admin startproject NAME_FOLDER .
      **Expectation is:** NAME_FOLDER folder, venv folder, manage.py file and requirements.txt file
8. Update settings.py to recognize **static** and **templates** folders
   **Expectation is:** templates and static folders are created  
   8.1. Inside of static you can create three subfolders called: js, css and images
9. Adding misc files: .gitignore, README.md

## Django Subcommands

1. To create a django app:
    - Both OS: python manage.py startapp APP_NAME (python3 if you're on a MAC)

2. To verify if we have issues/errors:
    - Both OS: python manage.py check

3. When you finish a model and you django to detect changes and create migrations files (MODEL):
    - Both OS: python manage.py makemigrations

4. To apply those migrations against the database:
    - Both OS: python manage.py migrate

## Django Database Migrations

### Display the status of database migrations

```bash
python3 manage.py showmigrations
```

### Create migration files based on changes to our models

```bash
python3 manage.py makemigrations
```

### Apply migrations to the database

```bash
python3 manage.py migrate
```

### Start the Django development server

```bash
python3 manage.py runserver
```

## Django Administration

### Create a superuser (administrator account)

```bash
python3 manage.py createsuperuser
```

### Change an existing user's password

```bash
python3 manage.py changepassword USERNAME
```

### Access the Django Administration website

http://127.0.0.1:8000/admin/

### Registering Models

To make a model available in Django Administration:

1. Open the application's admin.py file.
2. Import the model from models.py.
3. Register the model using admin.site.register().

```python
from django.contrib import admin
from .models import Post, Status

admin.site.register(Post)
admin.site.register(Status)
```

## Django Shell

The Django shell allows us to interact directly with
our database using Python commands and Django's ORM.

### Open the Django shell

```bash
python3 manage.py shell
```

### Import the User model

```python
from django.contrib.auth.models import User
```

### Retrieve all registered users

```python
User.objects.all()
```

### Display usernames and superuser status

```python
print(list(User.objects.values_list("username", "is_superuser")))
```

### Exit the Django shell

```python
exit()
```

## Django ORM (Object-Relational Mapping)

Django's ORM allows us to interact with a database
using Python instead of writing SQL statements directly.

### Import a model

```python
from posts.models import Post
```

### Retrieve all records

```python
Post.objects.all()
```

### Retrieve a specific record

```python
Post.objects.get(id=1)
```

### Retrieve records based on a condition

```python
Post.objects.filter(author_id=1)
```

### Retrieve records through a foreign key relationship

```python
Post.objects.filter(author__username="admin")
```

### Check whether a record exists

```python
User.objects.filter(email__iexact=email).exists()
```

### Common QuerySet Methods

| Method     | Purpose                                |
| ---------- | -------------------------------------- |
| all()      | Retrieves all records                  |
| get()      | Retrieves exactly one object           |
| filter()   | Retrieves records matching a condition |
| exclude()  | Excludes records matching a condition  |
| exists()   | Checks whether matching records exist  |
| count()    | Counts matching records                |
| order_by() | Sorts records                          |
| first()    | Retrieves the first matching record    |
| last()     | Retrieves the last matching record     |

### Field Lookups

Django uses two underscores to separate a field
from its lookup type.

| Lookup        | Purpose                                    |
| ------------- | ------------------------------------------ |
| \_\_exact     | Exact match                                |
| \_\_iexact    | Case-insensitive exact match               |
| \_\_contains  | Contains specified text                    |
| \_\_icontains | Contains text regardless of capitalization |
| \_\_gt        | Greater than                               |
| \_\_lt        | Less than                                  |
| \_\_gte       | Greater than or equal to                   |
| \_\_lte       | Less than or equal to                      |

### Difference Between get() and filter()

- get() returns exactly one object.
- get() raises an exception if no records or multiple
  records match.
- filter() returns a QuerySet containing zero, one,
  or multiple records.

## Django Generic Views

Generic views provide reusable functionality for
common web application operations.

### Importing Generic Views

```python
from django.views.generic import (
    TemplateView,
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView
)
```

### CRUD Operations

CRUD stands for Create, Read, Update, and Delete.

| Django View | Operation        | SQL Equivalent |
| ----------- | ---------------- | -------------- |
| ListView    | Read all records | SELECT         |
| DetailView  | Read one record  | SELECT WHERE   |
| CreateView  | Create a record  | INSERT         |
| UpdateView  | Update a record  | UPDATE         |
| DeleteView  | Delete a record  | DELETE         |

### Common View Attributes

| Attribute           | Purpose                                  |
| ------------------- | ---------------------------------------- |
| model               | Specifies the database model             |
| template_name       | Specifies the HTML template              |
| context_object_name | Names the context variable               |
| fields              | Determines which fields appear in a form |
| form_class          | Specifies which form the view uses       |
| success_url         | Determines the redirect destination      |
| next_page           | Determines the destination after logout  |

### Common View Methods

- as_view(): Converts a class-based view into a callable view.
- form_valid(): Runs when a form passes validation.
- get_context_data(): Retrieves and customizes context data.
- get_absolute_url(): Returns the URL of a model instance.
- super(): Accesses functionality from the parent class.

### URL Resolution

- reverse(): Resolves a named URL immediately.
- reverse_lazy(): Delays resolving a named URL until needed.

## Django Models

Models define the structure and relationships
of our database tables.

### Common Model Fields

| Field         | Purpose                            |
| ------------- | ---------------------------------- |
| CharField     | Stores short text                  |
| TextField     | Stores longer text                 |
| IntegerField  | Stores whole numbers               |
| BooleanField  | Stores True or False               |
| EmailField    | Stores email addresses             |
| DateTimeField | Stores dates and times             |
| ForeignKey    | Creates a many-to-one relationship |

### Common Field Options

| Option            | Purpose                                      |
| ----------------- | -------------------------------------------- |
| max_length        | Maximum number of characters                 |
| unique=True       | Prevents duplicate field values              |
| blank=True        | Allows an empty value during form validation |
| null=True         | Allows NULL values in the database           |
| default           | Provides a default value                     |
| help_text         | Displays instructions for a field            |
| auto_now_add=True | Sets the date when a record is created       |

### Primary Keys and Foreign Keys

- Primary Key (PK): Uniquely identifies a database record.
- Foreign Key (FK): Connects records between database tables.

### Foreign Key Deletion Options

| Option   | Purpose                                           |
| -------- | ------------------------------------------------- |
| CASCADE  | Deletes related records                           |
| PROTECT  | Prevents deletion when related records exist      |
| SET_NULL | Sets the foreign key to NULL (requires null=True) |

### String Representation

The **str** method returns a readable representation
of an object.

```python
def __str__(self):
    return self.name
```

## Django URL Configuration

Django uses URL patterns to connect incoming
requests to the appropriate views.

### Parent URL Configuration (config/urls.py)

```python
from django.urls import path, include
```

The include() function connects an application's
URL configuration to the main project.

```python
path("accounts/", include("accounts.urls")),
path("posts/", include("posts.urls")),
```

### Child URL Configuration

Each application can have its own urls.py file.

```python
from django.urls import path
from .views import CustomLoginView

urlpatterns = [
    path("login/", CustomLoginView.as_view(), name="login"),
]
```

### URL Parameters

- <int:pk>: Retrieves an integer primary key.
- <uidb64>: Retrieves an encoded user ID.
- <token>: Retrieves a password reset token.

### Named URLs

Named URLs allow us to reference routes without
hardcoding their complete paths.

```html
<a href="{% url 'login' %}">Login</a>
```

### Common URL Configuration Errors

- Missing commas between URL patterns.
- Missing parentheses after as_view().
- Incorrect view imports.
- Incorrect URL names.
- Connecting a URL to the wrong view.

## Django Template Language (DTL)

DTL allows us to display dynamic information
and use basic logic inside HTML templates.

### Template Inheritance

```django
{% extends "pagesTemplates/base.html" %}
```

### Load Static Files

```django
{% load static %}
```

### Load an External CSS File

```html
<link rel="stylesheet" href="{% static 'css/posts.css' %}" />
```

### Load an External JavaScript File

```html
<script src="{% static 'js/about.js' %}"></script>
```

### Template Blocks

```django
{% block content %}
{% endblock %}
```

### Display Variables

```django
{{ user.username }}
{{ post.title }}
```

### Conditional Statements

```django
{% if user.is_authenticated %}
    Logged in
{% else %}
    Logged out
{% endif %}
```

### For Loops

```django
{% for item in posts %}
    {{ item.title }}
{% empty %}
    No posts available.
{% endfor %}
```

### Template Filters

| Filter            | Purpose                                                   |
| ----------------- | --------------------------------------------------------- |
| truncatechars:150 | Limits the number of displayed characters                 |
| date:"M d, Y"     | Formats a date                                            |
| linebreaks        | Converts text line breaks into HTML paragraphs and breaks |

### Rendering Django Forms

```django
<form method="POST">
    {% csrf_token %}
    {{ form.as_p }}
    <button type="submit">Submit</button>
</form>
```

- POST submits information to the server.
- csrf_token helps protect against CSRF attacks.
- form.as_p automatically renders form fields as paragraphs.

## FSDI 113 - User Authentication

### Authentication vs. Authorization

- Authentication: Determines who the user is.
- Authorization: Determines what the user is allowed to do.

### Create the Accounts Application

1. Create the accounts application.
2. Register accounts in INSTALLED_APPS.
3. Create accounts/urls.py.
4. Connect accounts URLs to config/urls.py.
5. Create the accountsTemplates folder.
6. Implement authentication views and templates.

### Django's Built-in Authentication Views

```python
from django.contrib.auth.views import (
    LoginView,
    LogoutView,
    PasswordChangeView,
    PasswordChangeDoneView,
    PasswordResetView,
    PasswordResetDoneView,
    PasswordResetConfirmView,
    PasswordResetCompleteView
)
```

### Authentication View Responsibilities

| View                      | Purpose                                     |
| ------------------------- | ------------------------------------------- |
| LoginView                 | Authenticates users                         |
| LogoutView                | Ends the authenticated session              |
| PasswordChangeView        | Changes an existing password                |
| PasswordChangeDoneView    | Confirms a password change                  |
| PasswordResetView         | Requests a password reset                   |
| PasswordResetDoneView     | Confirms the reset request                  |
| PasswordResetConfirmView  | Validates the token and sets a new password |
| PasswordResetCompleteView | Confirms a successful reset                 |

### Login Redirect Configuration

Inside config/settings.py:

```python
LOGIN_REDIRECT_URL = "/"
```

### Logout Redirect Configuration

Inside the custom LogoutView:

```python
class CustomLogoutView(LogoutView):
    next_page = "/"
```

### Logout Form

Modern Django uses a POST request for logout.

```django
<form method="POST" action="{% url 'logout' %}">
    {% csrf_token %}
    <button type="submit">Logout</button>
</form>
```

### Check Authentication Status

```django
{% if user.is_authenticated %}
    Logged in as {{ user.username }}
{% endif %}
```

IMPORTANT: Hiding a link or button does not prevent
users from accessing its URL directly. Backend
authorization must also be implemented.

## Custom Registration Forms

The forms.py file contains custom forms and
additional form validation.

### Required Imports

```python
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
```

### Custom Registration Form

```python
class SignUpForm(UserCreationForm):

    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

    def clean_email(self):
        email = self.cleaned_data.get("email")

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "A user with that email already exists."
            )

        return email
```

### Form Validation Terminology

| Term             | Purpose                                    |
| ---------------- | ------------------------------------------ |
| UserCreationForm | Django's built-in registration form        |
| Meta             | Configures the model and form fields       |
| required=True    | Makes a field mandatory                    |
| clean_email()    | Performs custom email validation           |
| cleaned_data     | Contains processed and validated form data |
| ValidationError  | Rejects invalid form input                 |
| self             | Represents the current instance            |

### Connect the Custom Form to a View

Inside accounts/views.py:

```python
from .forms import SignUpForm

class RegisterView(CreateView):
    form_class = SignUpForm
    template_name = "accountsTemplates/register.html"
    success_url = reverse_lazy("login")
```

Django's UserCreationForm also validates usernames,
password confirmation, and configured password requirements.

## Password Change and Password Reset

### Password Change Workflow

1. User logs into their account.
2. User selects Change Password.
3. User enters their existing password.
4. User enters and confirms a new password.
5. Django validates and updates the password.
6. Django displays a confirmation page.

### Password Reset Workflow

1. User selects Forgot Password.
2. User enters their registered email address.
3. Django generates a secure password reset link
   for an eligible account.
4. User opens the reset link.
5. Django validates the reset token.
6. User enters and confirms a new password.
7. Django displays the completion page.
8. User logs in with the new password.

### Password Reset Email Variables

| Variable      | Purpose                     |
| ------------- | --------------------------- |
| protocol      | HTTP or HTTPS               |
| domain        | Website domain              |
| uid           | Encoded user ID             |
| token         | Secure password reset token |
| user.username | Account username            |

### Generate the Password Reset URL

```django
{{ protocol }}://{{ domain }}{% url 'password_reset_confirm' uidb64=uid token=token %}
```

### Validate the Password Reset Link

```django
{% if validlink %}
    {{ form.as_p }}
{% else %}
    <p>The password reset link is invalid.</p>
{% endif %}
```

### Local Email Configuration

Our current Django 6.1 project uses the MAILERS
configuration inside config/settings.py.

```python
MAILERS = {
    "default": {
        "BACKEND": "django.core.mail.backends.console.EmailBackend",
    },
}
```

The console backend displays outgoing emails in
the terminal instead of delivering them to an inbox.

Do not combine MAILERS with the deprecated
EMAIL_BACKEND setting.

### Password Reset Link Troubleshooting

Console emails may use quoted-printable encoding.

If a reset link is split across two lines with an
equals sign at the end of the first line:

1. Remove the wrapping equals sign.
2. Remove the line break.
3. Join both parts without spaces.
4. Open the complete link in the browser.

Never share an active password reset token.

## Django Application Security

### Common Security Vulnerabilities

| Vulnerability | Description                                              |
| ------------- | -------------------------------------------------------- |
| SQL Injection | Malicious input manipulates database queries             |
| XSS           | Malicious scripts execute in a user's browser            |
| CSRF          | Unauthorized requests use a user's authenticated session |
| Clickjacking  | Tricks users into clicking hidden page elements          |

### Security Best Practices

- Use Django's ORM with parameterized queries.
- Use CSRF tokens in POST forms.
- Validate user input.
- Validate uploaded files.
- Keep Django and dependencies updated.
- Use HTTPS in production.
- Configure authentication and authorization.
- Protect secret keys and database credentials.
- Disable DEBUG in production.
- Configure ALLOWED_HOSTS for production.
- Do not expose password reset tokens.
- Regularly test application security.

### HTTP Response Status Codes

| Code | Meaning               |
| ---- | --------------------- |
| 200  | Successful request    |
| 302  | Temporary redirect    |
| 400  | Bad request           |
| 403  | Forbidden             |
| 404  | Page not found        |
| 405  | Method not allowed    |
| 500  | Internal server error |

## Django Troubleshooting

### Common Django Errors

| Error                | Possible Cause                               |
| -------------------- | -------------------------------------------- |
| TemplateDoesNotExist | Incorrect template path or missing HTML file |
| FieldError           | Incorrect model field or field lookup        |
| ImportError          | Incorrect import or class name               |
| TypeError            | Incorrect function or method usage           |
| NameError            | Undefined variable or missing import         |
| IntegrityError       | Database constraint violation                |
| NoReverseMatch       | Incorrect URL name or missing URL parameters |
| ImproperlyConfigured | Incorrect or conflicting Django settings     |
| TemplateSyntaxError  | Incorrect Django template syntax             |
| OperationalError     | Database or migration issue                  |

### Troubleshooting Checklist

1. Read the last line of the traceback first.
2. Identify the file causing the error.
3. Check spelling and capitalization.
4. Check commas and parentheses.
5. Check indentation.
6. Verify imports.
7. Verify model field names.
8. Verify template paths.
9. Verify URL names and their associated views.
10. Save the modified files.
11. Run python3 manage.py check.
12. Restart the server if necessary.

### Stop the Development Server

Control + C

### Hard Refresh the Browser (Mac)

Command + Shift + R

### Project-Specific Reminders

- The base template is pagesTemplates/base.html.
- Authentication templates use accountsTemplates/.
- Django field lookups require two underscores.
- Class-based URL views require as_view().
- URL patterns must be separated by commas.
- urlpatterns is one word without an underscore.
- Check that each URL points to the correct view.
- Do not run migrations for simple HTML or CSS changes.

## Git and GitHub Commands

### Check the connected repository

```bash
git remote -v
```

### Check the current branch

```bash
git branch
```

### Retrieve changes from GitHub

```bash
git pull origin main
```

### Check modified and untracked files

```bash
git status
```

### Stage changes

```bash
git add .
```

### Commit changes

```bash
git commit -m "Description of changes"
```

### Push changes to GitHub

```bash
git push origin main
```

### Install Existing Project Dependencies

```bash
pip install -r requirements.txt
```

### Working Between Multiple Computers

Before starting:

1. Activate the virtual environment.
2. Pull the latest changes from GitHub.
3. Install missing dependencies if necessary.
4. Apply any new database migrations.

After finishing:

1. Save all files.
2. Check Git status.
3. Review and stage the appropriate files.
4. Commit changes.
5. Push to GitHub.

### Files to Exclude from GitHub

- venv/
- .venv/
- **pycache**/
- .env
- db.sqlite3 (when it contains private or local data)
- .DS_Store

Migration files should generally be committed to GitHub.

Remember that .gitignore does not automatically
remove files that Git is already tracking.

# ManyToManyField automatically creates a junction table.

# The junction table connects posts and comments using IDs.

# We do not need to manually create this intermediate model.

# Changes to database models require migrations.
