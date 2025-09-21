# Healthcare Backend API 🏥

Django REST API for healthcare management with JWT authentication.

## 🚀 Quick Setup

### Prerequisites
- Python 3.8+
- Docker & Docker Compose

### 1. Install Dependencies

# Create virtual environment
python -m venv healthcare_env

# Activate (Windows)
healthcare_env\Scripts\activate

# Activate (Mac/Linux)  
source healthcare_env/bin/activate

# Install packages
pip install -r requirements.txt

cp .env.example .env


# make db connection run this command from the root folder

docker-compose up -d

# Setup Django database
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser


python manage.py runserver
# API Available at: http://127.0.0.1:8000/


# script for automated test
python test_api.py

