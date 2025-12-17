# Django CMS Boilerplate

## Features
- **Custom User Model**: Ready for scalable authentication.
- **Premium Design**: Modern Vanilla CSS with Inter font and responsive layout.
- **Core App**: Structured for CMS content management.
- **Optimized Settings**: Static/Media, Templates, and Apps configured.

## Setup

1. Create virtual environment and install dependencies:
   ```bash
   python -m venv venv
   .\venv\Scripts\Activate
   pip install -r requirements.txt
   ```

2. Run migrations:
   ```bash
   python manage.py migrate
   ```

3. Create superuser:
   ```bash
   python manage.py createsuperuser
   ```

4. Run server:
   ```bash
   python manage.py runserver
   ```
