# 🧮 Final-Project-Calucator-App

## 🚀 Overview
This project implements full **BREAD functionality (Browse, Read, Edit, Add, Delete)** for calculations using **FastAPI**, **PostgreSQL/SQLite**, and a browser-based frontend UI.

Users can:
- Register and log in
- Create calculations
- View calculation history
- Edit or delete previous calculations
- Use the newly added **advanced operation: exponentiation**

---

## ✨ New Feature Added
This update introduces **exponentiation** across the full stack.

### Exponentiation
- New operation type: `exponentiation`
- Input format: exactly **two numbers**
  - first value = base
  - second value = exponent
- Example:
```json
{
  "type": "exponentiation",
  "inputs": [2, 3]
}
```
- Result:
```json
8
```

### What was updated
- **Backend model logic** to calculate exponentiation
- **Factory mapping** so the new type is created correctly
- **Pydantic schemas** to validate the new type and enforce exactly two inputs
- **Routes** so create and update operations support exponentiation properly
- **Frontend UI behavior** so users can select exponentiation and preview/edit results
- **Tests** covering unit logic, integration behavior, and end-to-end UI usage

---

## 🛠️ Tech Stack
- **Backend:** FastAPI
- **Database:** PostgreSQL (CI) / SQLite (local)
- **Frontend:** HTML, CSS, JavaScript
- **Testing:** Pytest, Playwright
- **CI/CD:** GitHub Actions
- **Containerization:** Docker + Docker Hub

---

## ⚙️ How to Run Locally

### 1. Clone the repo
```bash
git clone https://github.com/mooose22/Final-Project.git
cd Final-Project
```

### 2. Create virtual environment
```bash
python3.12 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
pip install bcrypt==4.0.1
```

### 4. Run the application
```bash
python -m uvicorn app.main:app --reload
```

### 5. Open in browser
- App: http://127.0.0.1:8000
- Swagger Docs: http://127.0.0.1:8000/docs

---

## 🐳 Docker

### Build image
```bash
docker build -t mooose22/Final-Project .
```

### Run container
```bash
docker run -p 8000:8000 mooose22/Final-Project
```

---

## 📊 Calculation Endpoints

| Operation | Endpoint |
|----------|----------|
| Browse | `GET /calculations` |
| Read | `GET /calculations/{id}` |
| Add | `POST /calculations` |
| Edit | `PUT /calculations/{id}` |
| Delete | `DELETE /calculations/{id}` |

### Supported calculation types
- `addition`
- `subtraction`
- `multiplication`
- `division`
- `exponentiation`

---

## 🧪 Testing
Run all tests:
```bash
pytest
```

### Test coverage added for exponentiation
- **Unit tests** verify exponentiation logic directly
- **Integration tests** verify schema validation, route handling, create/update behavior, and model factory support
- **E2E tests** verify front-end selection, submission, editing, and result display for exponentiation

---

## 📁 Files Updated In This Feature

### Backend
- `app/models/calculation.py`
  - added `Exponentiation` model
  - updated calculation factory mapping
- `app/schemas/calculation.py`
  - added `exponentiation` to the enum
  - added validation requiring exactly two inputs
- `app/main.py`
  - improved update route error handling for invalid calculation updates
- `app/operations/__init__.py`
  - added `power()` helper function for unit testing support

### Frontend
- `templates/dashboard.html`
  - added exponentiation to the operation selector
  - added client-side validation for exactly two inputs
- `templates/edit_calculation.html`
  - added exponentiation preview and validation
- `templates/view_calculation.html`
  - added exponentiation display symbol and visual support

### Tests
- `tests/unit/test_calculator.py`
  - added exponentiation unit tests
- `tests/integration/test_calculation.py`
  - added route and model integration coverage for exponentiation
- `tests/integration/test_calculation_schema.py`
  - added schema validation coverage for exponentiation
- `tests/e2e/test_fastapi_calculator.py`
  - added end-to-end UI workflow coverage for exponentiation

---

## ✅ Summary
This update adds a fully integrated **advanced calculator feature** using **exponentiation**, covering:
- backend logic
- API validation
- route handling
- front-end usage
- automated tests

The existing UI design remains unchanged; only the new feature was added.
