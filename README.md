# PELEC304 Login & Register (Django)

A working Login and Registration system built from the Activity #1 design.
Python + Django + HTML + CSS + SQLite. Beginner-friendly, with Django's built-in security features.

---

## Part 1. What each file does

| File | Purpose |
|---|---|
| `manage.py` | Runs Django commands (`runserver`, `migrate`, ...). |
| `requirements.txt` | Packages to install: Django and django-axes. |
| `config/settings.py` | All settings: apps, database, sessions, security, static files, email. **Edit `PYTHONANYWHERE_DOMAIN` here.** |
| `config/urls.py` | Top-level routing: `/admin/` and everything else goes to `accounts`. |
| `config/wsgi.py` | Entry point used by the web server. |
| `accounts/models.py` | Empty on purpose: we use Django's built-in `User`. |
| `accounts/forms.py` | `RegisterForm` and `LoginForm`: validation lives here. |
| `accounts/views.py` | The logic: register, login, logout, dashboard. |
| `accounts/urls.py` | Page addresses (`/login/`, `/register/`, password reset, ...). |
| `accounts/admin.py` | Nicer user list in the admin site. |
| `templates/base.html` | Shared page shell: your card, logo and message banners. |
| `templates/accounts/` | `login.html`, `register.html`, `dashboard.html`, `lockout.html`. |
| `templates/registration/` | The 4 Forgot Password pages + the reset email text. |
| `templates/partials/field.html` | One label + input + error message (reused everywhere). |
| `static/css/style.css` | Your Activity #1 design, moved from inline styles into classes. |
| `static/js/main.js` | Optional: hides success banners after 8 seconds. |

Your original Activity #1 files (`Main.dc.html`, `Register.dc.html`) are **not changed or deleted**.
They only run inside the design canvas, so their markup and styles were copied into the files above.

---

## Part 2. Run it on your own computer

You need Python 3.10 or newer. Check with `python --version`
(on Mac/Linux it may be `python3 --version`). If missing, install it from python.org
and tick **"Add python.exe to PATH"** on Windows.

1. Unzip the project, then open a terminal **inside the `pelec304_auth` folder** (the one containing `manage.py`).
2. Create a virtual environment (a private box for this project's packages):
   ```
   python -m venv venv
   ```
3. Activate it:
   - Windows (Command Prompt): `venv\Scripts\activate`
   - Windows (PowerShell): `venv\Scripts\Activate.ps1`
   - Mac/Linux: `source venv/bin/activate`

   You should now see `(venv)` at the start of the line.
4. Install the packages:
   ```
   pip install -r requirements.txt
   ```
5. Check for errors before going on:
   ```
   python manage.py check
   ```
   Expected: `System check identified no issues (0 silenced).`
6. Create the database tables:
   ```
   python manage.py migrate
   ```
   You will see many `OK` lines. A file `db.sqlite3` appears.
7. (Optional) Create an admin account:
   ```
   python manage.py createsuperuser
   ```
8. Start the server:
   ```
   python manage.py runserver
   ```
   Open http://127.0.0.1:8000/ in your browser. Press `Ctrl+C` to stop.

### Test checklist

- [ ] Register with an empty form: you see an error under each empty field.
- [ ] Register with mismatched passwords, a password like `12345678`, or an existing username/email: you see clear errors.
- [ ] Register correctly: you land on Login with a green "Account created" message.
- [ ] Log in with a wrong password: red error message.
- [ ] Log in with your username, then log out and log in with your email: both work.
- [ ] Open http://127.0.0.1:8000/dashboard/ while logged out: you are sent to Login.
- [ ] Log in: the dashboard shows your name and account info. Log Out returns you to Login.
- [ ] Wrong password 5 times for the same username: the "Too Many Attempts" page appears.
      To unlock early: log in to `/admin/` as superuser, open **Axes > Access attempts**, delete the row.
- [ ] Forgot Password: enter your email. The reset email is **printed in the terminal** running `runserver`. Copy its link into the browser.
- [ ] Log in as a normal user: no Admin Panel link. As a superuser: the link appears.

---

## Part 3. Deploy to PythonAnywhere

1. Create a free account at https://www.pythonanywhere.com (a "Beginner" account). Your username becomes your address: `USERNAME.pythonanywhere.com`.
2. **Edit settings.** On your computer, open `config/settings.py` and change
   `PYTHONANYWHERE_DOMAIN = "yourusername.pythonanywhere.com"` to your real address. Re-zip the project folder.
   (Or edit the file later in PythonAnywhere's **Files** tab.)
3. **Upload.** Files tab > upload the `.zip` into `/home/USERNAME/`.
4. **Unzip.** Open **Consoles > Bash** and run:
   ```
   cd ~
   unzip pelec304_auth.zip
   ls pelec304_auth
   ```
   You should see `manage.py` listed.
5. **Virtual environment.** In the same console (use the Python version you will choose in step 7):
   ```
   mkvirtualenv authenv --python=/usr/bin/python3.12
   cd ~/pelec304_auth
   pip install -r requirements.txt
   ```
   If `python3.12` is not found, run `ls /usr/bin/python3*` and use a version from the list (3.10 or newer).
6. **Database and static files:**
   ```
   python manage.py check
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py collectstatic
   ```
   Type `yes` if collectstatic asks to overwrite.
7. **Create the web app.** Web tab > **Add a new web app** > Next > **Manual configuration** > pick the same Python version as step 5. Then fill in these fields on the Web tab (replace USERNAME):
   - Source code: `/home/USERNAME/pelec304_auth`
   - Working directory: `/home/USERNAME/pelec304_auth`
   - Virtualenv: `/home/USERNAME/.virtualenvs/authenv`
   - Static files: URL `/static/` -> Directory `/home/USERNAME/pelec304_auth/staticfiles`
8. **WSGI file.** On the Web tab click the link to the WSGI configuration file (`/var/www/USERNAME_pythonanywhere_com_wsgi.py`). Delete everything in it and paste:
   ```python
   import os
   import sys

   path = "/home/USERNAME/pelec304_auth"
   if path not in sys.path:
       sys.path.append(path)

   os.environ["DJANGO_SETTINGS_MODULE"] = "config.settings"
   os.environ["DJANGO_DEBUG"] = "False"
   os.environ["DJANGO_SECRET_KEY"] = "PASTE-A-LONG-RANDOM-STRING-HERE"

   # Optional: send real "Forgot Password" emails through Gmail (see Part 4)
   # os.environ["EMAIL_HOST_USER"] = "yourname@gmail.com"
   # os.environ["EMAIL_HOST_PASSWORD"] = "your-16-character-app-password"

   from django.core.wsgi import get_wsgi_application
   application = get_wsgi_application()
   ```
   Make a secret key in the Bash console:
   ```
   python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
   ```
   Copy the output into `DJANGO_SECRET_KEY`. Save the file.
9. On the Web tab, switch **Force HTTPS** to Enabled, then press the green **Reload** button.
10. Visit `https://USERNAME.pythonanywhere.com`. After any later file change, press **Reload** again.

---

## Part 4. Forgot Password emails

- **On your computer:** the email prints in the terminal. Nothing to set up.
- **On PythonAnywhere free accounts:** only Gmail's SMTP server is allowed. Turn on 2-Step Verification for the Gmail account, create an **App password** (Google Account > Security > App passwords), then uncomment the two `EMAIL_...` lines in the WSGI file and paste the app password. Press Reload.
- Without those lines on PythonAnywhere, the reset email is written to the server log instead of being sent. That is fine for a demo (Web tab > Log files > server log).

---

## Part 5. Lesson concepts and where they appear

| Concept | Where |
|---|---|
| Authentication | `LoginForm` (an `AuthenticationForm`) and `login()` in `accounts/views.py` |
| Authorization | `@login_required` on `dashboard_view`; the Admin Panel link only for `is_staff` users (`dashboard.html`) |
| Password hashing | `User.objects.create_user()` in `RegisterForm.save()`; hashes are stored, never the real password |
| Sessions and cookies | `login()` creates a session; Remember Me sets its length in `login_view`; cookie settings in `settings.py` section 6 |
| CSRF protection | `{% csrf_token %}` in every POST form; `CsrfViewMiddleware` in `settings.py` |
| Form validation | `accounts/forms.py` and `AUTH_PASSWORD_VALIDATORS` in `settings.py` |
| Login security | django-axes: 5 failed attempts lock a username for 15 minutes (`settings.py` section 7) |

---

## Troubleshooting

- **`python` not recognized (Windows):** reinstall Python and tick "Add to PATH", or try `py` instead of `python`.
- **PowerShell blocks `Activate.ps1`:** use Command Prompt instead, or run `Set-ExecutionPolicy -Scope Process Bypass` first.
- **`No module named django`:** the virtual environment is not active, or step 4 was skipped.
- **PythonAnywhere "DisallowedHost":** `PYTHONANYWHERE_DOMAIN` in `settings.py` does not match your address exactly.
- **Page has no styling on PythonAnywhere:** re-run `collectstatic` and check the Static files mapping, then Reload.
- **"DJANGO_SECRET_KEY is not set":** add the `DJANGO_SECRET_KEY` line to the WSGI file.
- **"CSRF verification failed" after deploying:** check `PYTHONANYWHERE_DOMAIN` and that you visit the `https://` address.
- **Any other error on PythonAnywhere:** Web tab > Log files > **Error log**; the last lines say what is wrong.
