# Student Management System

A local browser-based web application built with Python Flask, HTML, CSS and SQLite.

## Features
- Dashboard with total student count
- Add student records
- View student records
- Search by student name or roll number
- Edit student records
- Delete student records
- SQLite database created automatically

## Requirements
- Python 3.9 or later
- Internet connection only for the initial Flask installation, unless Flask is already installed

## Run on Windows
1. Extract the ZIP file.
2. Open the `student_management_system` folder.
3. Click the folder address bar, type `cmd`, and press Enter.
4. Install Flask:
   `python -m pip install -r requirements.txt`
5. Start the website:
   `python app.py`
6. Open Chrome and visit:
   `http://127.0.0.1:5000`

Keep the terminal window open while using the website. Press `Ctrl + C` in the terminal to stop the server.

The `students.db` file is created automatically beside `app.py` the first time the application starts.

## Sample test record
- Roll Number: STU101
- Student Name: Arun Kumar
- Email: arun@example.com
- Department: Computer Science
- Year: Third Year

Use fictional sample details for the demonstration.

## Demonstration sequence
1. Start the Flask server and open the local website.
2. Explain the dashboard and total student count.
3. Add a sample student.
4. Show the new student in the records table.
5. Search using the student's name or roll number.
6. Edit a student's details and save.
7. Delete the sample record after showing the confirmation.
8. Explain that SQLite stores the records.

## Code explanation: section by section

### A. Imports and application setup
- `Flask` creates the web application.
- `render_template` displays HTML files from the templates folder.
- `request` reads form values and search text sent by the browser.
- `redirect` and `url_for` navigate to another page.
- `flash` displays success and error messages.
- `sqlite3` connects Python to the SQLite database.
- `Path` builds the database file path.
- `app = Flask(__name__)` creates the Flask application.
- `app.secret_key` allows flash messages to work. Change it before real deployment.
- `DATABASE` identifies the SQLite database file.

### B. Database functions
- `get_connection()` opens a connection to the database.
- `row_factory = sqlite3.Row` allows columns to be accessed by their names.
- `create_table()` creates the students table if it does not already exist.
- `id` is the primary key and is generated automatically.
- `roll_no` is unique, preventing duplicate roll numbers.
- The other columns store name, email, department and year.

### C. Dashboard route
- `@app.route("/")` maps the home-page URL to the `index()` function.
- `request.args.get("search", "")` reads the optional search term.
- SQL `LIKE` searches student names and roll numbers.
- `COUNT(*)` calculates the total number of student records.
- `render_template()` sends the records and count to `index.html`.

### D. Add student route
- `@app.route("/add", methods=["GET", "POST"])` supports displaying and submitting the form.
- A GET request displays the empty form.
- A POST request reads the entered student details.
- `strip()` removes extra spaces at the beginning and end.
- `all(data)` checks that all five fields contain values.
- `INSERT INTO` adds the student to SQLite.
- A duplicate roll number is handled with `sqlite3.IntegrityError`.
- `redirect()` returns the browser to the dashboard after a successful insert.

### E. Edit student route
- The student ID identifies which record should be edited.
- A SELECT query loads the existing record.
- If the record does not exist, the user is returned to the dashboard.
- A POST request reads the updated values.
- `UPDATE` changes the matching database record.
- A duplicate roll number is handled with an error message.

### F. Delete student route
- The route receives the student's ID.
- `DELETE FROM` removes that record from the database.
- The form uses POST so deletion is not triggered by simply opening a link.
- The browser asks for confirmation before submitting the delete form.

### G. HTML templates and CSS
- `base.html` provides the common header, navigation, message area and footer.
- `index.html` displays the dashboard, total count, search field and student table.
- `form.html` displays the add and edit form.
- Jinja template expressions display data supplied by Flask.
- `style.css` controls colours, spacing, layout, tables, buttons and responsive design.

## Important project notes
- This is a local educational demonstration, not a production-ready student information system.
- Do not use real sensitive student information in a public demonstration.
- The built-in Flask development server is intended for local development.
