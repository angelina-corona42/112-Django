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
