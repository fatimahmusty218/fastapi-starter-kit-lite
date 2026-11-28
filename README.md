# fastapi-starter-kit-lite
# FastAPI Starter Kit (Lite Preview)

A lightweight preview of the **FastAPI Starter Kit** showing the basic app setup and `/health` endpoint.

## Get the Complete Starter Kit
Skip the boilerplate and start building immediately with the full version on Gumroad:

👉 **[Download the Full FastAPI Starter Kit on Gumroad]([YOUR-GUMROAD-LINK])**

### What’s Inside the Full Kit
- **Modular Project Structure:** Cleanly separated `app/core/config.py`, `app/routers/items.py`, and `app/main.py`
- **Complete CRUD API (`/api/v1/items`):** Ready-to-use `GET`, `POST`, `PATCH`, and `DELETE` endpoints with Pydantic v2 validation and interactive Swagger docs (`/docs`)
- **Typed Environment Config:** `.env.example` + `pydantic-settings` pre-wired
- **Automated Test Suite:** Passing `pytest` + `TestClient` tests (`tests/test_items.py`) ready out of the box

## Run This Lite Preview
```bash
python -m pip install -r requirements.txt
python -m fastapi dev app/main.py
