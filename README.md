# Project Management System (PMS) - Flask

A comprehensive Project Management System built using the Flask framework.

## Features

- **Role-based Access Control**: Different access levels for Admin, Manager, and Member.
- **User Authentication**: Secure user registration, login, and session management.
- **Dashboards**: Customized views based on user roles and permissions.
- **Project Management**: Create, update, manage, and view projects.
- **Task Management**: Create tasks, assign them to users, and track their statuses and priorities.
- **Task Comments**: Real-time updates and discussions on specific tasks.
- **Notifications**: System-wide custom notifications for users.

## Technologies Used

- **Backend**: Python, Flask, Flask-Login, Flask-SQLAlchemy (or standard SQLAlchemy)
- **Database**: SQLite / SQLAlchemy ORM
- **Frontend**: HTML, CSS, JavaScript, Jinja2 template engine

## Project Structure

```text
pms_flask/
├── app/                  # Application package
│   ├── auth/             # Authentication blueprint for login/register
│   ├── dashboard/        # Dashboard blueprint
│   ├── templates/        # Jinja2 HTML templates
│   ├── extensions.py     # Database and other extensions
│   ├── models.py         # Database models (User, Project, Task, etc.)
│   └── __init__.py       # App factory and configuration setup
├── instance/             # Instance-specific database files and settings
├── venv/                 # Virtual environment
├── config.py             # Application configuration
├── requirements.txt      # Python dependencies
└── run.py                # Main application entry point
```

## Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd pms_flask
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Initialize the database:**
   ```bash
   # Depending on your specific database config/migrations setup:
   flask db upgrade
   # OR run a python shell to create tables
   # python -c "from app import create_app; from app.extensions import db; app=create_app(); app.app_context().push(); db.create_all()"
   ```

5. **Run the application:**
   ```bash
   python run.py
   ```
   The application will be accessible at `http://127.0.0.1:5000/`.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License.
