\# Git-Based Employee Management System



\## Project Overview

A Python-based Employee Management System that uses SQLite for storing employee records and Git for version control.



\## Features

\- Register new employees

\- View all employees

\- Update employee details

\- Delete employees with confirmation

\- Search employees by name or email

\- Automatic SQLite database and table creation

\- Input validation

\- Prevents duplicate employee email addresses



\## Technologies Used

\- Python 3

\- SQLite

\- Git

\- GitHub



\## Project Structure

```text

employee-management-system/

├── main.py

├── database.py

├── .gitignore

└── README.md

```



\## Requirements

\- Python 3 installed

\- Git installed



\## How to Run



1\. Open Command Prompt.

2\. Navigate to the project directory:

&#x20;  `cd /d C:\\Users\\medir\\employee-management-system`

3\. Run the application:

&#x20;  `python main.py`



The SQLite database is created automatically when the application runs.



\## Application Menu

1\. Register Employee

2\. View Employees

3\. Update Employee

4\. Delete Employee

5\. Search Employee

6\. Exit



\## Testing

\- Tested employee registration.

\- Tested employee listing.

\- Tested employee updates.

\- Tested deletion cancellation.

\- Tested employee search.

\- Verified Python syntax using `python -m py\_compile main.py database.py`.



\## Version Control

Git is used to track project changes through commits and feature branches. GitHub is used for remote repository hosting and Pull Request collaboration.



\## Limitations

\- This is a command-line application.

\- SQLite is used for local storage.

\- No login or role-based access control is implemented.

