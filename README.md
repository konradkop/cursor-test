# Flask REST API Sample

Simple Flask server with JSON endpoints, including CRUD routes for items.

## Requirements

- Python 3.10+ (3.11+ recommended)
- `pip`

## Setup

```bash
cd /home/myuser/workspaces/cursor-test-2
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run the server

```bash
python app.py
```

Server starts on `http://localhost:5000`.

## API Endpoints

- `GET /api/hello`
- `GET /api/items`
- `GET /api/items/<id>`
- `POST /api/items`
- `PUT /api/items/<id>`
- `DELETE /api/items/<id>`

## Example requests

```bash
# Hello
curl http://localhost:5000/api/hello

# List items
curl http://localhost:5000/api/items

# Create item
curl -X POST http://localhost:5000/api/items \
  -H "Content-Type: application/json" \
  -d '{"name":"first item"}'

# Get item
curl http://localhost:5000/api/items/1

# Update item
curl -X PUT http://localhost:5000/api/items/1 \
  -H "Content-Type: application/json" \
  -d '{"name":"updated item"}'

# Delete item
curl -X DELETE http://localhost:5000/api/items/1
```

## Notes

- Data is stored in memory (`items` list), so it resets when the app restarts.
- Virtual environment folders are ignored by git via `.gitignore`.
