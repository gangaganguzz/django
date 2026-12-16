# Book Club Visit Counter

## Project Description

Book Club Visit Counter is a Django web application that allows users to create an account, log in, and track how many times they visit the welcome page during their current session.

## Features

- User Registration (Signup)
- User Login
- User Logout
- Login-protected Welcome Page
- Session-based Visit Counter

## Technologies Used

- Python
- Django
- HTML
- SQLite

## Installation and Setup

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install Django:

```bash
pip install django
```

4. Run database migrations:

```bash
python manage.py migrate
```

5. Start the development server:

```bash
python manage.py runserver
```

6. Open the browser and visit:

`http://127.0.0.1:8000/`

## Project Structure

```text
bookclubproject/
│
├── bookclub/
│   ├── templates/
│   │   └── bookclub/
│   ├── views.py
│   ├── urls.py
│   └── models.py
│
├── bookclubproject/
│   ├── settings.py
│   └── urls.py
│
├── manage.py
└── README.md
```

## Author

Ganga