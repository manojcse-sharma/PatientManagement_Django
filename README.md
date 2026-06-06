# Django Patient Registration Project

## Overview
This is a simple Django app for registering patients and checking registration by Unique ID.

## Requirements
- Python 3.14 (system Python detected)
- Django 6.0.5 or later

## Setup
1. Open a terminal in `c:\Users\hp\OneDrive\Desktop\pthon`
2. Install dependencies:
   ```powershell
   C:/Users/hp/AppData/Local/Python/pythoncore-3.14-64/python.exe -m pip install Django==6.0.5 pytz
   ```

## Run the project
1. Apply migrations:
   ```powershell
   C:/Users/hp/AppData/Local/Python/pythoncore-3.14-64/python.exe manage.py migrate
   ```
2. Load sample dummy data:
   ```powershell
   C:/Users/hp/AppData/Local/Python/pythoncore-3.14-64/python.exe manage.py loaddata commoninfo/fixtures/sample_patients.json
   ```
3. Start the development server:
   ```powershell
   C:/Users/hp/AppData/Local/Python/pythoncore-3.14-64/python.exe manage.py runserver
   ```
4. Open your browser at `http://127.0.0.1:8000/`

## Sample dummy patients
- `PAT000001` — Alice Smith, alice.smith@example.com
- `PAT000002` — Bob Johnson, bob.johnson@example.com

## Notes
- The project package is `pthon`, which is required by `manage.py`.
- If you want to install from `requirements.txt`, update `Django==1.11.29` to a supported modern version or create a separate virtual environment with Django 1.11.
