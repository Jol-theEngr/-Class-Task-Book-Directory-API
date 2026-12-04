`# Class Task: Build a Book Directory API

Build a simple API for displaying information about books.

### Requirements

Your API should have the following endpoints:

1. `GET /` – Return a welcome message.
2. `GET /health` – Return the API status.
3. `GET /books` – Return a list of available books.
4. `GET /books/{book_title}` – Return information about a particular book, including its author and publication year.

### Additional Requirement
- If the requested book exists, return its information.
- If the book does not exist, return an appropriate error message with a `404` status code.

### Submission
- Save your code in `main.py`.
- Run your application using Uvicorn.
- Test all your endpoints using the FastAPI interactive documentation at `/docs`.

