# 🐍 Python Learning Projects

A collection of Python mini-projects and exercises covering core concepts — from modules and OOP to REST APIs and PostgreSQL database operations.

---

## 📁 Project Structure

```
Python/
├── API/                          # REST API consumption with requests
│   └── main.py
│
├── Advance Concepts of function/ # OOP & Inheritance
│   ├── OOP.py                    # Point class – distance & midpoint
│   └── Single_Inheritance        # Person → Student inheritance demo
│
├── DBConnectivity/               # PostgreSQL CRUD with psycopg2
│   ├── main.py
│   └── .env.example              # Environment variable template
│
├── modules/                      # Python standard library & sklearn
│   ├── main.py                   # math module import styles
│   └── Assignment1.py            # Boston dataset – StandardScaler
│
├── VE/                           # Virtual environment experiments
│   └── main.py
│
├── .gitignore
└── README.md
```

---

## 🚀 Topics Covered

| Module | Topic |
|--------|-------|
| `API` | Consuming a public REST API (`requests` library) |
| `Advance Concepts of function` | Object-Oriented Programming, Single Inheritance, `super()` |
| `DBConnectivity` | PostgreSQL CRUD (Create, Read, Update, Delete) with `psycopg2` |
| `modules` | Importing Python modules, aliases, `from … import`, scikit-learn |
| `VE` | Virtual environments (`venv`) |

---

## ⚙️ Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/<your-username>/Python.git
cd Python
```

### 2. Create a virtual environment (recommended)
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

Each sub-project may have its own requirements. Common ones:

```bash
pip install requests psycopg2-binary scikit-learn pandas
```

---

## 🗄️ Database Setup (DBConnectivity)

The `DBConnectivity` project connects to a local **PostgreSQL** database.

1. Copy the environment template:
   ```bash
   cp DBConnectivity/.env.example DBConnectivity/.env
   ```
2. Fill in your credentials in `DBConnectivity/.env`:
   ```
   DB_NAME=postgres
   DB_USER=postgres
   DB_PASSWORD=your_password_here
   DB_HOST=localhost
   DB_PORT=5432
   ```
3. Create the required table in your PostgreSQL instance:
   ```sql
   CREATE TABLE employees (
       id         SERIAL PRIMARY KEY,
       name       VARCHAR(100),
       department VARCHAR(100),
       salary     NUMERIC
   );
   ```
4. Run the script:
   ```bash
   python DBConnectivity/main.py
   ```

> ⚠️ **Never commit your `.env` file or any file containing real passwords to Git.**

---

## 📡 API Project

Fetches user data from the public [JSONPlaceholder](https://jsonplaceholder.typicode.com/) API and prints each user's name, email, and city.

```bash
python API/main.py
```

---

## 🏗️ OOP & Inheritance

### `OOP.py` – Point class
Demonstrates a `Point` class with:
- `distance_from_origin()` — Euclidean distance from (0, 0)
- `midpoint(p1, p2)` — midpoint between two points
- `Distance_bet_2Points(p1, p2)` — distance between two points

```bash
python "Advance Concepts of function/OOP.py"
```

### `Single_Inheritance` – Person → Student
Shows single inheritance and `super()` usage.

```bash
python "Advance Concepts of function/Single_Inheritance"
```

---

## 📦 Modules

Demonstrates three styles of importing Python modules (`math`) and a scikit-learn data preprocessing example using the Boston dataset.

```bash
python modules/main.py
python modules/Assignment1.py
```

---

## 🛠️ Tech Stack

- **Language**: Python 3.x
- **Libraries**: `requests`, `psycopg2`, `scikit-learn`, `pandas`
- **Database**: PostgreSQL

---

## 📝 License

This project is open-source and available under the [MIT License](LICENSE).
