Django Movie Review - Complete Demo
=================================

What's included:
- Django project with app 'reviews'
- Auth (login/signup/logout) using Django auth
- Movie model, Review model, 20 demo movies included as fixture
- Migrations included so you don't need to run makemigrations
- Modern UI with Bootstrap 5 and a responsive layout
- Contact and About modals, profile page, search, pagination

Quick start:
1. Create & activate virtualenv:
   python -m venv env
   env\Scripts\activate   (Windows)  OR  source env/bin/activate  (mac/linux)

2. Install requirements:
   pip install -r requirements.txt

3. Run migrations (this creates tables):
   python manage.py migrate

4. Load demo movies:
   python manage.py loaddata reviews/fixtures/movies.json

5. (Optional) Create superuser for admin:
   python manage.py createsuperuser

6. Run server:
   python manage.py runserver
