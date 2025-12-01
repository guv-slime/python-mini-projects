# 1. Python Mini Projects

This repository highlights some of the terminal-based Python applications I've made. I built these projects to practice working with files and data handling in Python.

## 2. Apps

### To-do List App

This app lets you Add, Remove, and Complete tasks. To-do's are stored in memory only.

ADD - Lets you add a task
REMOVE - Deletes a task permanently
COMPLETE - Marks a task as complete, while keeping it in your list
EXIT - Exits the program

### Contact Book App

This app lets you Add, Update, Delete, and View Contacts that are stored in a JSON file.

Add - Creates a new contact object {'name', 'city', 'phone'}
Update - Updates/Adds new contact information (new keys/updates old values)
Delete - Deletes a contact
View Contacts - Displays all contact objects from the contacts.json file
Exit - Exits the program

## 3. Installation

```bash
git clone https://github.com/guv-slime/python-mini-projects.git
cd python-terminal-apps
```

## 4. Usage

### Run Todo App

```bash
cd todo_app
python todo.py
python3 todo.py # if using Linux/Mac OS
```

![Todo App Screenshot](/assets/todo.png)

### Run Contact Book App

```bash
cd contact_book
python contact_book.py
python3 contact_book.py # if using Linux/Mac OS
```

![Contact Book App Screenshot](/assets/contact_book.png)

## 5. Future Projects

- Weather App (in progress)
  - Provides forecast for the week based on selected location
  - Uses OpenWeather API
- Movie Database App (in progress)
  - Add/Search for movies in SQLite Database
  - Store titles, genres, years, ratings
- Magic: The Gathering Feedback App (planning)
  - Allows you to leave feedback for other people's decks and displays deck scores for different evaluation metrics
  - Fullstack Application using Django
    - User Authentication
    - Scryfall REST API integration
    - SQL database
