# Ipswich Retail DevOps PoC

This repository contains a Django-based e-commerce Proof of Concept for the Ipswich Retail case study.

## Features

- Django 4.2 MVC / MVT structure
- Simple product catalogue
- SQLite for local development
- Docker + docker-compose for containerised deployment
- GitHub Actions CI (lint + tests)
- Whitenoise for static files

## Quick start (local)

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env  # or create your own
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Visit http://127.0.0.1:8000/

## Docker

```bash
docker-compose up --build
```

## Tests

```bash
pytest
```
