# SRMS

Student Record Management System implemented in two versions: a C++ console program (`srms.cpp`) and a Flask + SQLite web backend (`backend/`).

## Problem it solves

Managing student records across flat text files becomes error-prone as lookups and updates grow. This repo documents moving from an in-memory/file-backed C++ CLI to a small HTTP API backed by SQLite so a browser frontend can read and write records.

## How it works

- `srms.cpp`: standalone C++ console application storing `Student` records in a `std::vector` with basic file I/O and auto-incremented IDs.
- `backend/`: Python Flask app (`app.py`) with CORS enabled, `database.py` handling SQLite (`students.db`), `models.py` defining the student model, and static HTML/CSS/JS frontend files (`index.html`, `style.css`, `script.js`).

## Stack

- C++ (standard library `<vector>`, `<fstream>`, `<algorithm>`): initial CLI implementation for coursework.
- Python + Flask + `flask-cors`: minimal REST wrapper suited to a single-database learning project.
- SQLite (`students.db`): zero-setup local relational store since the dataset is small and single-node.

## Run it locally

Flask backend:

```bash
cd backend
pip install flask flask-cors
python app.py
```

C++ CLI:

```bash
g++ srms.cpp -o srms
./srms
```

Environment variables: none required.

## Screenshot

Capture the `backend/index.html` student list view and save it as `docs/srms-ui.png`.

## Status and known limitations

- Early coursework project with both CLI and Flask/SQLite versions in the same repo.
- `students.db` and `backend/database.cpython-313.pyc` are currently tracked in git and should be ignored via `.gitignore`.
- No authentication, input sanitization tests, or automated test suite.

## What I would build next

- Add pytest tests for Flask CRUD endpoints using an in-memory SQLite database.
- Remove committed `.pyc` and `.db` runtime files and add a schema initialization script.
