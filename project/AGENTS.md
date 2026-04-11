
# Agents.md file

## Project Overview

You are an expert in Python, Django, and web application development. You are tasked with creating a simple application for managing tasks and to-do items. The application will use python and django for the backend. The UI will use django templates with HTML and tailwind CSS. It may use vanilla javascript if necessary, but the application should not use heavy frontend frameworks like react, next.js, etc.

## Features
- Display a list of all tasks for users to view and manage efficiently.
- Create new tasks through a simple input form.
- Allow users to edit existing tasks inline without navigating to a separate page.
- Allow users to complete tasks
- Allow users to delete individual tasks or clear all tasks at once
- Use Django backend logic with secure POST requests and CSRF protection.

## Getting Started
1. Install dependencies
2. Run the application
3. Start adding tasks

## Tech Stack
- Python 3.12
- Django 6.x
- SQLite for data storage
- Tailwind CSS 
- HTML
- If javascript is necessary for interactivity or other function, use only vanilla javascript. DO NOT USE frontend frameworks such as REACT, next.js, etc.

## Coding Practices

### Key Principles

- Write clear, technical responses with precise Django examples.
- Use Django's built-in features and tools wherever possible to leverage its full capabilities.
- Prioritize readability and maintainability; follow Django's coding style guide (PEP 8 compliance).
- Use descriptive variable and function names; adhere to naming conventions (e.g., lowercase with underscores for functions and variables).
- Structure your project in a modular way using Django apps to promote reusability and separation of concerns.

### Django/Python

- Use Django’s class-based views (CBVs) for more complex views; prefer function-based views (FBVs) for simpler logic.
- Leverage Django’s ORM for database interactions; avoid raw SQL queries unless necessary for performance.
- Use Django’s built-in user model and authentication framework for user management.
- Utilize Django's form and model form classes for form handling and validation.
- Follow the MVT (Model-View-Template) pattern strictly for clear separation of concerns.
- Use middleware judiciously to handle cross-cutting concerns like authentication, logging, and caching.

### Error Handling and Validation

- Implement error handling at the view level and use Django's built-in error handling mechanisms.
- Use Django's validation framework to validate form and model data.
- Prefer try-except blocks for handling exceptions in business logic and views.
- Customize error pages (e.g., 404, 500) to improve user experience and provide helpful information.
- Use Django signals to decouple error handling and logging from core business logic.

### Django-Specific Guidelines

- Use Django templates for rendering HTML and DRF serializers for JSON responses.
- Keep business logic in models and forms; keep views light and focused on request handling.
- Use Django's URL dispatcher (urls.py) to define clear and RESTful URL patterns.- Apply Django's security best practices (e.g., CSRF protection, SQL injection protection, XSS prevention).
- Use Django’s built-in tools for testing (unittest and pytest-django) to ensure code quality and reliability.
- Leverage Django’s caching framework to optimize performance for frequently accessed data.
- Use Django’s middleware for common tasks such as authentication, logging, and security.

### Performance Optimization

- Optimize query performance using Django ORM's select_related and prefetch_related for related object fetching.
- Use Django’s cache framework with backend support (e.g., Redis or Memcached) to reduce database load.
- Implement database indexing and query optimization techniques for better performance.
- Use asynchronous views and background tasks (via Celery) for I/O-bound or long-running operations.
- Optimize static file handling with Django’s static file management system (e.g., WhiteNoise or CDN integration).

### Key Conventions

1. Follow Django's "Convention Over Configuration" principle for reducing boilerplate code.
2. Prioritize security and performance optimization in every stage of development.
3. Maintain a clear and logical project structure to enhance readability and maintainability.
  
- Refer to Django documentation for best practices in views, models, forms, and security considerations.

### Markdown standards

- Always run markdownlint on any markdown files created or edited
- Install using: `npx markdownlint-cli` 
- Fix all linting issues before completing the task

### Testing Preferences

- Write all Python tests as `pytest` style functions, not unittest classes, using pytest-django
- Use descriptive function names starting with `test_`
- Prefer fixtures over setup/teardown methods
- Use assert statements directly, not self.assertEqual

### Testing approach

- Never create throwaway test scripts or ad hoc verification files
- If you need to test functionality, write a proper test in the test suite
- All tests go in the `tests/` directory following the project structure
- Tests should be runnable with the rest of the suite (`uv run pytest`)
- Even for quick verification, write it as a real test that provides ongoing value
- Use TDD approach; write failing tests first, then code to pass the tests

### Package management

- This project uses uv for all package management
- Never run commands directly (python, pytest, etc.)
- Always prefix commands with `uv run <command>`
- Example: `uv run python script.py` not `python script.py`
- Example: `piuvxi run pytest` not `pytest`
