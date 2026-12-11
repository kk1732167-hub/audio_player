# SoundSpace music player

A Flask, Jinja, and SQLite internship project with Listener, Creator, and Admin areas.

## Run on Windows

Open PowerShell in the folder containing `run.py`:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python run.py
```

Open `http://127.0.0.1:5000`. The app creates or updates its SQLite database at `instance/music_player.sqlite3` on startup.

## Create a private admin account

Admin is not shown on the public login page. Create an admin account from the project terminal; Flask will ask for the email, name, and password:

```powershell
flask --app music_app create-admin
```

Then open `http://127.0.0.1:5000/auth/admin` to sign in. The password is stored as a hash in SQLite, not in the source code.

## Features

- **Listener:** search and filter approved tracks, play audio, like tracks, create and browse playlists, add tracks to playlists, and report tracks.
- **Creator:** upload audio, edit or delete your tracks, and view play counts. New uploads wait for admin approval.
- **Admin:** approve or unpublish tracks, delete tracks, deactivate or reactivate accounts, and resolve listener reports.

When signing up, choose Listener or Creator. The same role must be selected on the login form. Admin uses the separate private sign-in above.

## Audio uploads

Creators can upload MP3, WAV, OGG, M4A, AAC, or FLAC files up to 100 MB. Only upload audio you own or have permission to share. Uploaded audio is stored under `music_app/static/audio/` and is excluded from the project ZIP by `.gitignore`.

## Main files

- `run.py`: starts the local web server
- `config.py`: Flask settings and database path
- `music_app/auth/routes.py`: account creation, public login, and private admin login
- `music_app/main/routes.py`: listener, creator, and admin actions
- `music_app/database.py`: database setup, migrations, and admin creation command
- `music_app/schema.sql`: SQLite tables
- `music_app/templates/`: Jinja pages
- `music_app/static/`: CSS, JavaScript, and uploaded audio
- `instance/`: local SQLite database

This is a learning project. Before hosting it publicly, set a private `SECRET_KEY`, add CSRF protection and rate limits, and review upload and account security.
