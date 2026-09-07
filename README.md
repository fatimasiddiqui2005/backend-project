# ProfileHub

A backend application for managing **user authentication and profiles**, built with **FastAPI, PostgreSQL, and SQLAlchemy**.

ProfileHub was developed as a practical backend project to gain hands-on experience with REST APIs, database design, authentication, password security, and backend application structure.

## 🚀 Features

* User registration
* User login and authentication
* Secure password hashing
* JWT-based authentication
* User profile management
* PostgreSQL database integration
* SQLAlchemy ORM
* Pydantic schemas for data validation
* REST API endpoints
* Environment-based configuration for sensitive information

## 🛠️ Tech Stack

| Technology       | Purpose                     |
| ---------------- | --------------------------- |
| Python           | Backend programming         |
| FastAPI          | REST API framework          |
| PostgreSQL       | Relational database         |
| SQLAlchemy       | Database ORM                |
| Pydantic         | Request/response validation |
| JWT              | Authentication              |
| Passlib / bcrypt | Password hashing            |
| Uvicorn          | Application server          |
| Git & GitHub     | Version control             |

## 📁 Project Structure

```text
ProfileHub/
│
├── app/
│   ├── auth/
│   │   ├── __init__.py
│   │   └── security.py
│   │
│   ├── database/
│   │   ├── __init__.py
│   │   ├── connection.py
│   │   └── models.py
│   │
│   ├── __init__.py
│   ├── main.py
│   └── schemas.py
│
├── index.html
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/fatimasiddiqui2005/profilehub.git
cd profilehub
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell prevents script activation, you can run the virtual environment's Python executable directly.

### 4. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root containing your local configuration.

For example:

```env
DATABASE_URL=your_database_connection_string
SECRET_KEY=your_secret_key
```

**Do not commit your ****`.env`**** file or real credentials to GitHub.**

### 6. Run the application

```powershell
python -m uvicorn app.main:app --reload
```

The API will run locally at:

```text
http://127.0.0.1:8000
```

FastAPI's interactive documentation is available at:

```text
http://127.0.0.1:8000/docs
```

## 🔐 Authentication

ProfileHub uses secure password hashing for user credentials and token-based authentication for protected API functionality.

Authentication-related functionality is organized separately inside the `app/auth/` package, while database-related functionality is contained within `app/database/`.

## 🗄️ Database

ProfileHub uses **PostgreSQL** as its relational database and **SQLAlchemy** to interact with the database through Python models.

The database layer is organized under:

```text
app/database/
```

This separation keeps database configuration and models independent from the API routes and application logic.

## 🎯 What I Learned

This project helped develop practical experience with:

* Building REST APIs with FastAPI
* Structuring a Python backend application
* Connecting a backend to PostgreSQL
* Working with SQLAlchemy
* Designing database models
* User authentication
* Password hashing and security
* JWT authentication
* Request and response validation
* Managing environment variables
* Using Git and GitHub for version control

## 🔮 Future Improvements

Potential future improvements include:

* Role-based authorization
* Refresh tokens
* Expanded profile functionality
* Profile search
* AI-powered profile features
* Embeddings and semantic search
* RAG-based functionality
* Vector database integration
* Docker containerization
* Cloud deployment

## 👩‍💻 Author

**Fatima Siddiqui**

Software Engineering Student | Backend Development & AI/ML
