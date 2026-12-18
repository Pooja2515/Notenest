# 📝 NoteNest – Personal Notes Management System

NoteNest is a web-based Personal Notes Management System developed using **Python and FastAPI**. It allows users to securely register, log in, and manage their personal notes through a simple and user-friendly interface.

The application uses JWT-based authentication to protect user access and ensures that each user can manage only their own notes.

## 🚀 Features

### 🔐 User Authentication
- User Registration
- User Login and Logout
- Password Hashing using Argon2
- JWT-Based Authentication
- HTTP-only Cookie for Token Storage

### 📒 Notes Management
- Create Notes
- View Personal Notes
- Update Existing Notes
- Delete Notes
- User-specific Notes Access

### 👤 User Profile
- View Username
- View Email Address
- Personal Dashboard

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend Programming |
| FastAPI | Web Framework |
| MySQL | Database |
| SQLAlchemy ORM | Database Operations |
| PyJWT | JWT Authentication |
| pwdlib (Argon2) | Password Hashing |
| Jinja2 | Template Rendering |
| HTML | Frontend Structure |
| CSS | Frontend Styling |

## 📂 Project Structure

```text
notenest/
│
├── routes/
│   ├── __init__.py
│   ├── auth.py
│   └── notes.py
│
├── templates/
│   ├── home.html
│   ├── register.html
│   ├── login.html
│   ├── dashboard.html
│   ├── profile.html
│   └── notes.html
│
├── main.py
├── database.py
├── dependencies.py
├── models.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/notenest.git
```

### 2. Navigate to the Project Folder

```bash
cd notenest
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure MySQL Database

Create a MySQL database:

```sql
CREATE DATABASE notenest_db;
```

Update your MySQL connection details in `database.py`.

### 7. Run the Application

```bash
uvicorn main:app --reload
```

### 8. Open in Browser

```text
http://127.0.0.1:8000
```

## 🔒 Authentication and Security

- Passwords are securely hashed using Argon2.
- JWT tokens are used for user authentication.
- Authentication tokens are stored in HTTP-only cookies.
- Protected pages require a valid login.
- Users can access and manage only their own notes.

## 📚 Concepts Learned

Through this project, I gained practical experience in:

- FastAPI Routing and Dependencies
- JWT Authentication
- Password Hashing and Verification
- SQLAlchemy ORM
- MySQL Database Integration
- CRUD Operations
- Cookie-Based Authentication
- Jinja2 Template Rendering
- User-specific Data Management


## 👩‍💻 Developer

**Pinnamareddy Pooja**

