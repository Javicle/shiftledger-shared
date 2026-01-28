# 📦 `shiftledger-shared`

Shared domain models and schemas for the ShiftLedger ecosystem.

This package contains common SQLAlchemy models and Pydantic schemas used across multiple services (FastAPI backend, Telegram bot).

---

## ✨ Features

* Shared SQLAlchemy ORM models
* Shared Pydantic schemas
* Single source of truth for domain entities
* Independent versioning

---

## 📥 Installation

### From GitHub

```bash
pip install git+https://github.com/Javicle/shiftledger-shared.git
```

### Local development

```bash
pip install -e .
```

---

## 🚀 Usage

### Settings

```python
from shiftledger_shared.config import settings
```

### Pydantic schemas

```python
from shiftledger_shared.schemas import SaleReportCreate
```

---

## 🧱 Project structure

```
shiftledger_shared/
├── models.py
├── config.py
└── __init__.py
```

---


## 🧰 Tech stack

* Python 3.11+
* SQLAlchemy
* Pydantic
* Pydantic-settings

---

## 📄 License

MIT

---

## 🔗 Used by

* [shiftledger (backend & bot)](https://github.com/Javicle/shiftledger)

---
