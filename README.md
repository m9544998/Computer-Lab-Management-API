# Computer-Lab-Management-API
# Computer Lab Management API

A professional RESTful API built using **Flask** and **SQLite** to manage computer records in a computer lab.

This project allows users to add computers, view all computers, get computer details by ID, and delete computer records. It is designed for beginners learning Flask REST APIs and SQLite.

---

#  Project Overview

The Computer Lab Management API helps schools, colleges, and universities manage computer lab records. It demonstrates CRUD operations, reusable database connections, input validation, and error handling using Flask and SQLite.

---

# Features

* Add Computer
* View All Computers
* Get Computer By ID
* Delete Computer
* Input Validation
* Error Handling
* JSON Responses
* SQLite Database

---
#  Technologies Used

* Python 3
* Flask
* SQLite3
* REST API
* JSON

---

#  Project Structure

```text
computer-lab-management-api/
│
├── app.py
├── computer_lab.db
├── README.md
└── requirements.txt
```

---

# ⚙️ Installation

## 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/computer-lab-management-api.git
```

## 2. Open the Project Folder

```bash
cd computer-lab-management-api
```

## 3. Install Dependencies

```bash
pip install flask
```

## 4. Run the Application

```bash
python app.py
```

The server will start at:

```text
http://127.0.0.1:5000
```

---

#  Database Schema

```sql
CREATE TABLE computers(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    computer_name TEXT NOT NULL,
    lab_number TEXT NOT NULL,
    status TEXT NOT NULL
);
```

---

#  API Endpoints

| Method | Endpoint        | Description        |
| ------ | --------------- | ------------------ |
| POST   | /computers      | Add Computer       |
| GET    | /computers      | View All Computers |
| GET    | /computers/<id> | Get Computer By ID |
| DELETE | /computers/<id> | Delete Computer    |

---

#  Add Computer

### Request

```json
{
    "computer_name": "Dell OptiPlex 7010",
    "lab_number": "Lab-1",
    "status": "Available"
}
```

### Response

```json
{
    "message": "Computer added successfully",
    "computer_id": 1
}
```

---

#  View All Computers

### Request

```http
GET /computers
```

### Response

```json
[
    {
        "id": 1,
        "computer_name": "Dell OptiPlex 7010",
        "lab_number": "Lab-1",
        "status": "Available"
    }
]
```

---

#  Get Computer By ID

### Request

```http
GET /computers/1
```

### Response

```json
{
    "id": 1,
    "computer_name": "Dell OptiPlex 7010",
    "lab_number": "Lab-1",
    "status": "Available"
}
```

---

# Delete Computer

### Request

```http
DELETE /computers/1
```

### Response

```json
{
    "message": "Computer deleted successfully"
}
```

---

#  Best Practices Used

* Input Validation
* Error Handling using `try...except`
* Reusable Database Connection (`get_db()`)
* RESTful API Design
* JSON Responses
* Clean and Readable Code

---

# Learning Outcomes

By completing this project, you will learn:

* Flask Routing
* CRUD Operations
* SQLite Database Integration
* REST API Development
* JSON Request & Response
* Backend Project Structure
* API Error Handling

---

# Future Improvements

* Update Computer Information
* Processor Details
* RAM Size
* Operating System
* Search Computer by Lab Number
* Search by Status
* Computer Condition (Working / Under Repair)
* Last Maintenance Date

---

#  Author

**Maheen Asad**

Learning Flask • SQLite • REST API Development

---

## GitHub Portfolio

This project is part of my Flask + SQLite REST API practice series. Each project helps me improve my backend development skills by implementing CRUD operations, database integration, input validation, and error handling.

If you found this project useful, consider giving it a star on GitHub.
