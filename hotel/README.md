# Ledger HMS

Ledger HMS is a Django-based hotel management system for handling reservations, check-ins, room status, customers, billing, and staff access.

## Setup

1. Create and activate a virtual environment.
2. Install packages:
   `pip install -r requirements.txt`
3. Apply migrations:
   `python manage.py migrate`
4. Create a superuser:
   `python manage.py createsuperuser`
5. Run the development server:
   `python manage.py runserver`

## Notes

- The project uses SQLite for local development and can be adapted to PostgreSQL for production.
- Availability targets of 99.9% are a deployment concern and should be addressed through monitoring, redundancy, and infrastructure planning in production.
