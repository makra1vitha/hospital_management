# Hospital Management System (Django)

Welcome! This project is a Hospital Management System created using the Django framework. It's designed as a learning tool for undergraduate students to understand the fundamentals of building web applications with Django.

This guide will walk you through setting up and running the project on your local machine.

## Table of Contents
1.  [Project Overview](#project-overview)
2.  [Features](#features)
3.  [Technology Stack](#technology-stack)
4.  [Project Structure](#project-structure)
5.  [Step-by-Step Setup Guide](#step-by-step-setup-guide)
6.  [How to Use the Application](#how-to-use-the-application)
7.  [Next Steps & Contribution](#next-steps--contribution)

---

## Project Overview

This application provides a simple interface to manage hospital-related data, including patient records, staff information, appointments, medical details, and billing. It demonstrates core Django concepts such as models, views, templates, URLs, and the admin interface.

## Features

*   **Patient Management:** Create, view, update, and delete patient records.
*   **Staff Management:** Manage hospital staff, including doctors and nurses.
*   **Appointment Scheduling:** Schedule and manage patient appointments with doctors.
*   **Medical Records:** Attach medical details and prescriptions to appointments.
*   **Billing System:** Generate and track billing information for appointments.

## Technology Stack

*   **Backend:** Python, Django
*   **Database:** Oracle DB (as configured in `settings.py`)
*   **Data Generation:** Faker (for creating sample data)

## Project Structure

Here is a brief overview of the key directories and files:

```
hospital_management/
├── core/                  # The main Django app containing our project's logic
│   ├── models.py          # Defines the database structure (Patient, Staff, etc.)
│   ├── views.py           # Handles the logic for processing requests and returning responses
│   ├── urls.py            # Defines the URL patterns for the `core` app
│   ├── templates/         # Contains the HTML files for the user interface
│   └── management/commands/ # Contains custom management commands like `populate_data`
├── hospital_management/     # The Django project configuration directory
│   ├── settings.py        # Contains all project settings, including database configuration
│   └── urls.py            # The main URL configuration for the entire project
├── manage.py              # A command-line utility for interacting with your Django project
└── requirements.txt       # A list of all Python packages required for this project
```

---

## Step-by-Step Setup Guide

Follow these instructions carefully to get the project running.

### Step 1: Prerequisites

Make sure you have the following software installed on your computer:
*   **Python (version 3.8 or newer):** [Download Python](https://www.python.org/downloads/)
*   **Git:** [Download Git](https://git-scm.com/downloads/)
*   **An Oracle Database:** This project is configured to use an Oracle database. You will need access to an Oracle instance. You can use a local installation or a cloud service.

### Step 2: Clone the Project

First, download the project files from the repository using Git.

```bash
# Open your terminal or command prompt
git clone https://github.com/your-username/hospital-management.git

# Navigate into the newly created project directory
cd hospital-management
```

### Step 3: Create a Virtual Environment

It is a best practice to use a virtual environment to keep the project's dependencies separate from your system-wide Python packages.

```bash
# Create a virtual environment named 'venv'
python -m venv venv

# Activate the virtual environment
# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```
After activation, you will see `(venv)` at the beginning of your terminal prompt.

### Step 4: Install Required Packages

Install all the necessary Python libraries listed in the `requirements.txt` file.

```bash
# The 'pip' command is Python's package installer
# The '-r' flag tells pip to install from a file
pip install -r requirements.txt
```

### Step 5: Configure the Database

This is a critical step. The project is configured to connect to an Oracle database. You must update the database settings to match your own Oracle setup.

1.  Open the `hospital_management/settings.py` file.
2.  Locate the `DATABASES` section.
3.  Update the `USER`, `PASSWORD`, and `NAME` fields with your Oracle database credentials. The `NAME` field usually corresponds to the connection string (e.g., `localhost/orclpdb` or a similar TNS name).

```python
# hospital_management/settings.py

DATABASES = {
    "default": {
        'ENGINE': 'django.db.backends.oracle',
        'NAME': 'your_db_connection_string', # e.g., 'localhost/free'
        'USER': 'your_db_user',             # e.g., 'system'
        'PASSWORD': 'your_db_password',       # e.g., 'your_password'
    }
}
```

### Step 6: Run Database Migrations

This command creates the tables in your database based on the models defined in `core/models.py`.

```bash
python manage.py migrate
```

### Step 7: Create a Superuser (Admin Account)

To access the admin panel, you need to create a superuser account.

```bash
python manage.py createsuperuser
```

The command will prompt you to create a username, email, and password. Choose a strong password. This will be your login for the admin area.

### Step 8: Populate the Database with Sample Data

The project includes a custom command to fill the database with realistic fake data, which is very helpful for testing.

```bash
# This command runs the script in core/management/commands/populate_data.py
python manage.py populate_data
```
You should see messages indicating that data is being created.

### Step 9: Run the Development Server

You're all set! Now, start the Django development server.

```bash
python manage.py runserver
```

The server will start, and you can view your application by opening a web browser and navigating to:

**[http://127.0.0.1:8000/](http://127.0.0.1:8000/)**

---

## How to Use the Application

### Main Application

*   **Home Page:** `http://127.0.0.1:8000/` - The main landing page.
*   **View Patients:** `http://127.0.0.1:8000/core/patients/`
*   **View Staff:** `http://127.0.0.1:8000/core/staff/`
*   ...and so on for appointments, medicals, and billings.

You can navigate through the application to create, update, and delete records using the web interface.

### Admin Panel

The Django admin is a powerful interface for managing your data.

*   **URL:** `http://127.0.0.1:8000/admin/`
*   **Login:** Use the superuser account you created in Step 7.

Here, you can directly and safely interact with all the data in your database.

---

## Next Steps & Contribution

This project is a starting point. Here are some ideas for how you could expand it:
*   Implement user authentication for doctors and patients.
*   Add a search functionality.
*   Improve the user interface and styling.
*   Write tests for the application logic.

Feel free to fork this repository and experiment. Happy coding!