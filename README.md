# 🐍 Python Learning Projects

A collection of Python scripts covering core concepts — from modules and OOP to REST APIs and PostgreSQL database operations.

---

## 📁 Files

| File | Concept |
|------|---------|
| `api_rest_requests.py` | Consuming a public REST API using the `requests` library |
| `oop_point_class.py` | Object-Oriented Programming — `Point` class with distance & midpoint methods |
| `oop_single_inheritance.py` | Single Inheritance — `Person` → `Student` using `super()` |
| `db_postgresql_crud.py` | PostgreSQL CRUD (Create, Read, Update, Delete) using `psycopg2` |
| `modules_import_styles.py` | Python module import styles — normal, alias (`as`), `from … import` |
| `sklearn_data_preprocessing.py` | Data preprocessing with scikit-learn — `StandardScaler` on the Boston dataset |

---

## ⚙️ Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/<your-username>/Python.git
cd Python
```

### 2. Create and activate a virtual environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install requests psycopg2-binary scikit-learn pandas
```

---

## 📄 Script Details

### `api_rest_requests.py`
Fetches user data from the public [JSONPlaceholder](https://jsonplaceholder.typicode.com/) API and prints each user's name, email, and city.
```bash
python api_rest_requests.py
```

---

### `oop_point_class.py`
Demonstrates a `Point` class with:
- `distance_from_origin()` — Euclidean distance from (0, 0)
- `midpoint(p1, p2)` — midpoint between two points
- `Distance_bet_2Points(p1, p2)` — distance between two points

```bash
python oop_point_class.py
```

---

### `oop_single_inheritance.py`
Shows single inheritance where `Student` extends `Person`, and `super()` is used to call the parent constructor.
```bash
python oop_single_inheritance.py
```

---

### `db_postgresql_crud.py`
Performs CRUD operations on a PostgreSQL `employees` table.

**Prerequisites:**
- A running PostgreSQL instance
- Set the following environment variables before running:
  ```bash
  # Windows (PowerShell)
  $env:DB_NAME="postgres"
  $env:DB_USER="postgres"
  $env:DB_PASSWORD="your_password"
  $env:DB_HOST="localhost"
  $env:DB_PORT="5432"
  ```
- Create the table first:
  ```sql
  CREATE TABLE employees (
      id         SERIAL PRIMARY KEY,
      name       VARCHAR(100),
      department VARCHAR(100),
      salary     NUMERIC
  );
  ```

```bash
python db_postgresql_crud.py
```

> ⚠️ **Never hardcode passwords in source code.**

---

### `modules_import_styles.py`
Demonstrates three ways to import Python modules:
1. Normal import (`import math`)
2. Alias import (`import math as m`)
3. Selective import (`from math import sqrt`)

```bash
python modules_import_styles.py
```

---

### `sklearn_data_preprocessing.py`
Loads the Boston housing dataset and applies `StandardScaler` to standardize features.
```bash
python sklearn_data_preprocessing.py
```

---

## 🛠️ Tech Stack

- **Language**: Python 3.x
- **Libraries**: `requests`, `psycopg2`, `scikit-learn`, `pandas`
- **Database**: PostgreSQL

---

## 📝 License

This project is open-source and available under the [MIT License](LICENSE).
