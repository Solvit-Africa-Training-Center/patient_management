# Patient Management System

A Django-based web application for managing patient records with a modern, responsive interface.

## Features

- **Patient Management**: Create, read, update, and delete patient records
- **User Authentication**: Secure login/logout functionality
- **Modern UI**: Responsive design with Bootstrap-inspired styling
- **Admin Interface**: Django admin panel for data management
- **Form Validation**: Client and server-side validation
- **Success Messages**: User feedback for all operations

## Technology Stack

- **Backend**: Django 5.0.2
- **Database**: SQLite (default)
- **Frontend**: HTML5, CSS3, JavaScript
- **Authentication**: Django's built-in authentication system

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd patient_mgmt
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Set up environment variables**
   - Copy `env_example.txt` to `.env`
   - Update the `SECRET_KEY` with a secure value
   - Adjust other settings as needed

6. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

7. **Create a superuser**
   ```bash
   python manage.py createsuperuser
   ```

8. **Run the development server**
   ```bash
   python manage.py runserver
   ```

9. **Access the application**
   - Main application: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

## Project Structure

```
patient_mgmt/
├── patient_mgmt/          # Django project settings
│   ├── settings.py        # Project configuration
│   ├── urls.py           # Main URL configuration
│   └── wsgi.py           # WSGI configuration
├── patients/             # Main application
│   ├── models.py         # Patient model
│   ├── views.py          # View functions
│   ├── forms.py          # Form definitions
│   ├── admin.py          # Admin interface
│   ├── urls.py           # App URL patterns
│   ├── templates/        # HTML templates
│   └── static/           # CSS, JS, images
├── manage.py             # Django management script
├── requirements.txt      # Python dependencies
├── env_example.txt       # Environment variables example
└── README.md            # This file
```

## Usage

### For Administrators

1. **Access Admin Panel**: Go to `/admin/` and login with superuser credentials
2. **Manage Patients**: Use the admin interface to view, edit, and delete patient records
3. **User Management**: Create and manage user accounts

### For Regular Users

1. **Login**: Use the login form at `/accounts/login/`
2. **View Patients**: See all patient records in a table format
3. **Add Patients**: Click "Add New Patient" to create new records
4. **Edit Patients**: Click "Edit" next to any patient record
5. **Delete Patients**: Click "Delete" and confirm the action

## Security Features

- **Authentication Required**: All patient operations require login
- **CSRF Protection**: All forms include CSRF tokens
- **Input Validation**: Server-side validation for all form inputs
- **Secure Headers**: Django security middleware enabled

## Customization

### Adding New Fields

1. Update the `Patient` model in `patients/models.py`
2. Run `python manage.py makemigrations`
3. Run `python manage.py migrate`
4. Update forms and templates as needed

### Styling

- Main stylesheet: `patients/static/patients/style.css`
- Base template: `patients/templates/base.html`
- Responsive design included

## Deployment

### Production Settings

1. Set `DEBUG = False` in settings
2. Configure a production database (PostgreSQL recommended)
3. Set up static file serving
4. Configure environment variables
5. Use HTTPS in production

### Environment Variables

Create a `.env` file with:
```
SECRET_KEY=your-secure-secret-key
DEBUG=False
ALLOWED_HOSTS=your-domain.com
DATABASE_URL=your-database-url
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For support and questions, please open an issue in the repository. 