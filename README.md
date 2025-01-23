# Bookieslip Django + Neo4j REST API

REST API backend for bookieslip.com: Django, Django REST Framework, Neo4j (Neomodel), JWT auth, and Stripe subscription support.

## Setup

- Python 3.10+
- Neo4j running (e.g. `NEO4J_BOLT_URL=bolt://localhost:7687`)
- `pip install -r requirements.txt`
- `python manage.py migrate` (for Django auth/sessions if using SQLite for auth)
- Set `DJANGO_SECRET_KEY`, `STRIPE_SECRET_KEY`, `STRIPE_WEBHOOK_SECRET` in production

## API base

- Auth: `/api/auth/` (register, login, refresh, logout, profile)
- Picks: `/api/picks/` (today, detail, history, vote, tallies)
- Feed: `/api/feed/` (posts, comments, stories)
- Polls: `/api/polls/`
- AI chat: `/api/ai/`
- Bankroll: `/api/bankroll/`
- Gamification: `/api/gamification/`
- Live: `/api/live/`
- Notifications: `/api/notifications/`
- Subscription: `/api/subscription/` (status, manage, webhook)

## Tech

- Django 4.2+, DRF, Simple JWT, Neomodel, Stripe, django-ratelimit, CORS.

---

This repository is private.

## License

Proprietary. All rights reserved.
