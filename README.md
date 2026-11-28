# Task Manager Web Application – Infrastructure as Code (IaC)

## 1. Project Overview

This project is a simple Task Manager web application developed using Python and Flask. It allows users to add tasks, view their task list, and mark tasks as completed.

The project demonstrates Infrastructure as Code (IaC) by using a Python setup script to automate the preparation and startup of the application environment.

## 2. Objectives

- Demonstrate the fundamentals of Infrastructure as Code.
- Automate application environment setup using Python.
- Install required dependencies automatically.
- Create the necessary folders and configuration files.
- Start the application using a Python virtual environment.
- Demonstrate idempotency and basic error handling.

## 3. Technologies Used

- Python
- Flask
- pytest
- PowerShell / Windows Terminal
- Git and GitHub (for version control)

## 4. Project Files

| File or folder | Purpose |
|---|---|
| `app.py` | Contains the Task Manager web application. |
| `setup.py` | Automates environment setup and application startup. |
| `requirements.txt` | Lists the Python dependencies. |
| `test_app.py` | Contains automated application tests. |
| `config.json` | Stores default application configuration information. |
| `data/` | Stores task data. |
| `.venv/` | Contains the Python virtual environment. |
| `.gitignore` | Excludes generated files and local environment files from Git. |
| `IAc_Explanation.md` | Explains the IaC concepts demonstrated by the project. |

## 5. Prerequisites

- Windows with PowerShell.
- Python installed and available through the `py` command.
- Visual Studio Code or another code editor.

Git is required when preparing and submitting the project through GitHub.

## 6. Setup and Execution

1. Open the project folder in Visual Studio Code.
2. Open the integrated terminal.
3. Run the following command:

   `py setup.py`

4. Allow the script to prepare the environment, install dependencies, create the required resources, and start the application.
5. Open `http://127.0.0.1:5000` in a web browser.
6. Use the application to add tasks and mark them as completed.

To stop the application, press `Ctrl + C` in the terminal.

## 7. Running the Tests

After stopping the application, run:

`.\.venv\Scripts\python.exe -m pytest -v`

The automated tests verify the homepage, task creation, task completion, and handling of empty task submissions.

## 8. Infrastructure as Code Design

The Python setup script automates environment preparation through code rather than requiring each setup step to be performed manually. It checks for required files, creates a virtual environment when necessary, installs dependencies, creates the data directory, generates default configuration when missing, and starts the application.

The script is designed to support repeated execution without unnecessarily recreating existing resources or overwriting existing configuration.

## 9. Limitations

This project is a small demonstration application developed for an academic Infrastructure as Code assignment. It runs locally on the computer and is not intended for production use. The application does not include user authentication, multi-user access control, or a production database. Task information is stored in a local JSON file. The setup script creates a default configuration file, but the current application does not read its host and port settings from that file.

The setup script is designed for repeatable execution, although dependency installation is performed each time it runs. The project currently targets a local Python environment and does not provision cloud infrastructure.

## 10. Version Control

The project uses Git and GitHub for version control. The repository records project files and changes, while `.gitignore` excludes the virtual environment, Python cache files, pytest cache, and local task data.

Repository: https://github.com/Sranjithaa/task-manager-iac

## 11. Conclusion

This project demonstrates how Python can automate the preparation and startup of a web application environment. By checking required files, creating a virtual environment, installing dependencies, preparing application resources, and handling setup failures, the script reduces manual setup work and supports repeatability. Automated tests help verify the application's core functions, while GitHub provides version control and a record of project changes.

## Continuous Integration and Continuous Delivery (CI/CD)

### Overview

The Task Manager application uses GitHub Actions to implement a CI/CD pipeline. The pipeline automates application testing and deployment whenever new code is pushed to the main branch.

### CI/CD Workflow

The pipeline consists of two main jobs:

**1. Build and Test**
- Checks out the project repository.
- Sets up the Python environment.
- Installs the required dependencies.
- Runs automated tests using pytest.
- Verifies the functionality of the Task Manager application.

**2. Deploy Task Manager**
- Runs only when the Build and Test job is successful.
- Executes the existing Python Infrastructure as Code (IaC) script.
- Starts the Task Manager application.
- Verifies that the application is accessible.

### Failure Handling

If an automated test fails, the deployment job is skipped. This prevents an application with failing tests from proceeding to deployment.

### Pipeline Trigger

The workflow is automatically triggered whenever code is pushed to the main branch. It can also be started manually through GitHub Actions.

### Tools Used

- GitHub – Version control and source code repository.
- GitHub Actions – CI/CD automation.
- Python – Application and infrastructure automation.
- Pytest – Automated testing.

### Deployment Environment

The pipeline executes the IaC setup and application deployment on a temporary GitHub Actions runner. It demonstrates automated deployment but does not provide permanent public hosting.