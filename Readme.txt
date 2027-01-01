Little Lemon Restaurant API
==========================

This is a Django and Django REST Framework learning project. See README.md for
setup, API routes, and test instructions.

There are no built-in reviewer credentials. To seed sample data and a local
administrator account, set LITTLELEMON_ADMIN_PASSWORD in your private .env
file before running:

    python manage.py seed_littlelemon

Request an authentication token from /api-token-auth/ using the administrator
account created in your own environment. Do not commit credentials or tokens.
