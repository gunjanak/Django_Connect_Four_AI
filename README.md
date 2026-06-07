# Connect Four Arena — Django Project

A full Django web application for Connect Four vs a Minimax AI with ELO tracking.

## Quick Start

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser   # optional, for /admin/
python manage.py runserver
```

Open http://127.0.0.1:8000/

## Features

- User registration & login (custom AbstractUser)
- Connect Four vs Minimax AI with alpha-beta pruning
- 7 difficulty levels (depth 1–7, AI ELO 700–1900)
- ELO system: K=32, AI ELO scales with depth
- Game result saved via POST to /game/save/ after every game
- Profile dashboard: ELO trend chart, depth stats table, recent games
- Hover preview, center-column ordering, win animation

## URL Map

| URL | View |
|-----|------|
| `/` | → `/game/` |
| `/game/` | Difficulty picker |
| `/game/play/?depth=N` | Play vs AI |
| `/game/save/` | POST — save result |
| `/profile/` | Player dashboard |
| `/accounts/register/` | Register |
| `/accounts/login/` | Login |
| `/admin/` | Django admin |

## ELO by Depth

| Depth | AI ELO |
|-------|--------|
| 1 | 700 |
| 2 | 900 |
| 3 | 1100 |
| 4 | 1300 |
| 5 | 1500 |
| 6 | 1700 |
| 7 | 1900 |

Starting player ELO: 1200. K-factor: 32.
