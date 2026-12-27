# Student Management Portal

A responsive full-stack student management project built with Python Flask, SQLite, HTML and CSS.

## Features
- Responsive landing page and student dashboard
- Add, view, edit and delete student records (CRUD)
- Search by student name, email or course
- Required-field and email validation
- Duplicate email protection
- SQLite database is created automatically

## Requirements
- Python 3.9 or newer
- pip

## Run locally (Windows)
1. Extract the ZIP file.
2. Open the extracted folder in VS Code.
3. Open Terminal in VS Code.
4. Run:

   ```bash
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   python app.py
   ```

5. Open http://127.0.0.1:5000 in your browser.

## Main pages
- `/` - Landing page
- `/students` - Student directory and search
- `/students/add` - Add a student
- `/students/edit/1` - Edit a student (use an existing record ID)
- `/about` - Project information

## GitHub and deployment
Upload the project files and folders to a new GitHub repository. For production deployment, configure a persistent hosted database (for example, PostgreSQL). SQLite files on serverless platforms such as Vercel are generally temporary and should not be used for permanent student records. Do not store real or sensitive student information in a public demo.

## Project structure
```text
Student-Management-Portal/
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── students.html
│   ├── student_form.html
│   └── about.html
└── static/
    └── css/
        └── style.css
```
