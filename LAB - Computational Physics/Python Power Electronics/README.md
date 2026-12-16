# Python Power Electronics (PPE)

Django web app for simulating power electronics circuits.

## Requirements

- Python 3.11+ (required by Django 5.2 / NumPy 2.4 / pandas 3)
- Windows (for `run.bat`); other OSes can use the manual steps below

## Setup (once)

```bat
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run

**Easy way (Windows):** double-click `run.bat`. It starts the server and opens http://127.0.0.1:8000/ in your browser.

**Manual:**

```bat
cd simulator_interface
..\.venv\Scripts\python manage.py runserver
```

Then open http://127.0.0.1:8000/. Press `Ctrl+C` in the terminal to stop.

Linux/macOS: `source .venv/bin/activate`, then `cd simulator_interface && python manage.py runserver`.

## Notes

- `run.bat` expects the virtual environment at `.venv` in the project root.
- If the app complains about the database, run `python manage.py migrate` inside `simulator_interface`.
