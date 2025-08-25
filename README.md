# To-Do List Application

A simple, persistent to-do list application that runs in the command line. Manage your tasks efficiently without leaving the terminal.

## Description

This project is a command-line based to-do list application written in Python. It allows users to add, view, delete, and mark tasks as complete. All tasks are saved to a `tasks.json` file, ensuring that your to-do list persists even after you close the program.

## Features

-   **Add Tasks:** Quickly add new tasks to your list.
-   **View Tasks:** Display all current tasks with their completion status (Done/Not Done).
-   **Mark as Done:** Mark tasks as complete once you've finished them.
-   **Delete Tasks:** Remove tasks you no longer need.
-   **Persistent Storage:** Tasks are automatically saved to `tasks.json` and loaded when the application starts.

## How to Use

1.  **Prerequisites:**
    -   Make sure you have Python 3 installed on your system.
2.  **Clone the repository (or download the files):**
    ```bash
    git clone [https://github.com/your-username/your-repository-name.git](https://github.com/your-username/your-repository-name.git)
    cd your-repository-name
    ```
3.  **Run the script:**
    Execute the `main.py` script from your terminal.
    ```bash
    python main.py
    ```
4.  **Use the menu:**
    Once the script is running, you will see a menu with options to manage your tasks. Just enter the number corresponding to the action you want to perform.

## File Structure

-   `main.py`: The main Python script containing all the application logic.
-   `tasks.json`: The JSON file where all your tasks are stored. This file is created automatically if it doesn't exist.
