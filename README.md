# CHIME: Chunking & Hash Integrity Management Engine

**Live demo:** https://chime-drive.onrender.com (free hosting, so the first visit can take about a minute to wake up)

CHIME combines several Google Drive accounts into one storage space. A file is split into chunks in the browser, and the chunks are spread across the connected Drive accounts. A manifest records where each chunk is stored. When you download the file, CHIME puts it back together and checks that nothing was changed or lost.

## Features

- **Multiple Drive accounts:** connect several Google accounts with OAuth (django-allauth) and see each account's free space on one dashboard.
- **Chunked, resumable uploads:** files are sliced in the browser with an adjustable chunk size, and each chunk is sent through Google Drive's resumable upload API.
- **Integrity checks:** SHA-256 hashes are computed for every chunk and for the whole file. Hashing works on a stream of the file, so a large file is never loaded into memory at once.
- **Manifest per file:** a manifest stored in PostgreSQL holds each chunk's account, Drive file ID, size and checksum.
- **Download and reassembly:** chunks are fetched from their accounts and joined back into the original file.
- **Health check:** CHIME compares each chunk's stored hash with the metadata Google Drive reports. It flags chunks that are missing or don't match.
- **Token handling:** Google access tokens are refreshed automatically before they expire.

## Tech stack

Python, Django 5, PostgreSQL, django-allauth (Google OAuth), Google Drive API v3, JavaScript (Web Crypto API), HTML and CSS.

## Project structure

```
config/              Django settings and URLs
core/                accounts, dashboard, Drive quota lookup
drive_integration/   upload sessions, chunk proxy, manifests, download, health check
static/              front-end JS (chunking, hashing, upload, download) and CSS
templates/           Django templates
```

## Deployment

The live demo runs on Render (free web service) with a Neon Postgres database. The build command is
`pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate`;
the migrations also create the Google sign-in app and the admin user from the `GOOGLE_CLIENT_*` and
`DJANGO_SUPERUSER_*` environment variables.

## Running locally

1. Create a virtual environment and install the dependencies:
   ```
   python -m venv .venv
   .venv\Scripts\activate        # Windows
   pip install -r requirements.txt
   ```
2. Create a `.env` file in the project root:
   ```
   SECRET_KEY=change-me
   DEBUG=True
   DATABASE_URL=postgres://user:password@localhost:5432/chime
   ALLOWED_HOSTS=127.0.0.1,localhost
   ```
3. Run the migrations:
   ```
   python manage.py migrate
   ```
4. Create OAuth credentials in Google Cloud with the Drive API turned on, then register them (Windows PowerShell):
   ```
   .\Setup-Allauth-Google.ps1 -ClientId <id> -ClientSecret <secret>
   ```
5. Start the server, then open http://127.0.0.1:8000:
   ```
   python manage.py runserver
   ```

## Author

Md. Rafat Aman, North South University
