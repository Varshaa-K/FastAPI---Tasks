# Phase 1 : FastAPI Fundamentals

What is FastAPI?
 - Modern python framework used to develop the we application and Rest Apl's with minimal code.

How to set up the Virtual Environments?
 - python -m venv venv
 - ./venv/Scripts/Activate.ps1

Install the dependencies :

pip install "fastapi[standard]"
pip install sqlalchemy
pip install psycopg2-binary

How to run the program or application?

- python -m uvicorn main:app --reload

# Phase 2: Create student's CRUD API's

- Register a student – POST
- View all students – GET
- Search by ID – GET
- Update student – PUT
- Delete student – DELETE

# Phase 3 – Pydantic validation and error handling

- Request schemas, required fields, email validation, HTTP status codes, and exception handling.
  BaseModel, Field, EmailStr

