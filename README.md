# FoodFlow Django App

Professional Django redesign of the Food Delivery Time Estimation ML project.

## What is included

- Email and password login with a custom user model
- Registration, profile update, logout, password reset views
- Bootstrap 5 responsive UI with dark mode, toasts, live UI helpers
- MongoDB-backed food catalog, orders, and prediction history through MongoEngine
- Staff dashboard for foods, users, orders, and prediction history
- Existing `rfr_model.pkl` integrated unchanged through `prediction/services.py`

## Run locally

```powershell
cd E:\djangoproject
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Make sure MongoDB is running locally at `mongodb://localhost:27017/`, or set:

```powershell
$env:MONGO_URI="mongodb://localhost:27017/"
$env:MONGO_DB_NAME="FOOD_DELIVERY_APP"
```

The app seeds sample foods automatically on the home or foods page if the `Foods` collection is empty.
