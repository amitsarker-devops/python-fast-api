# Movie Notebook API

A beginner-friendly REST API built with **Python, FastAPI, and Pydantic** to manage a personal movie collection.

This project demonstrates the fundamental concepts of API development, including CRUD operations, query parameters, data validation, error handling, and API documentation.

## Features

- **Get All Movies:** Retrieve all movies from the collection.
- **Search Movies:** Search movies by title.
- **Filter Movies:** Filter movies by genre.
- **Get Random Movie:** Retrieve a randomly selected movie.
- **Get Movie by ID:** Find a specific movie using its ID.
- **Add Movie:** Add a new movie to the collection.
- **Update Movie:** Update existing movie information.
- **Delete Movie:** Remove a movie from the collection.
- **Movie Statistics:** View total movies, watched movies, and genre statistics.
- **Data Validation:** Validate incoming data using Pydantic.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| FastAPI | Web API framework |
| Pydantic | Data validation |
| uv | Python project and dependency management |
| Uvicorn | ASGI server (used by FastAPI CLI) |
| Postman | API testing |

## Project Structure

```text
movie-notebook-api/
│
├── main.py
├── pyproject.toml
├── uv.lock
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
cd movie-notebook-api
```

### 2. Install Dependencies

If you have `uv` installed:

```bash
uv sync
```

Alternatively, install the required packages manually:

```bash
pip install fastapi uvicorn
```

### 3. Run the Development Server

Using uv:

```bash
uv run fastapi dev main.py
```

Or using Uvicorn:

```bash
uvicorn main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

## API Documentation

FastAPI automatically generates interactive API documentation.

Once the server is running, visit:

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

You can explore and test all API endpoints directly from your browser.

## API Endpoints

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API status |
| GET | `/movies` | Get all movies |
| GET | `/movies?genre=sci-fi` | Filter movies by genre |
| GET | `/movies?q=inception` | Search movies by title |
| GET | `/movies/random` | Get a random movie |
| GET | `/movies/{movie_id}` | Get a movie by ID |
| POST | `/movies` | Add a new movie |
| PATCH | `/movies/{movie_id}` | Update a movie |
| DELETE | `/movies/{movie_id}` | Delete a movie |
| GET | `/stats` | Get movie statistics |

## Example API Requests

### 1. Get All Movies

**Request:**

```http
GET /movies
```

**Example Response:**

```json
[
  {
    "id": 1,
    "title": "Inception",
    "director": "Christopher Nolan",
    "year": 2010,
    "rating": 8.8,
    "genres": ["sci-fi", "thriller"],
    "watched": true
  }
]
```

### 2. Filter Movies by Genre

**Request:**

```http
GET /movies?genre=sci-fi
```

Returns only movies belonging to the `sci-fi` genre.

### 3. Search Movies by Title

**Request:**

```http
GET /movies?q=inception
```

Returns movies whose titles contain the search term.

### 4. Get a Random Movie

**Request:**

```http
GET /movies/random
```

Returns one randomly selected movie.

### 5. Get a Movie by ID

**Request:**

```http
GET /movies/1
```

Returns the movie with ID `1`.

### 6. Add a New Movie

**Request:**

```http
POST /movies
```

**Request Body:**

```json
{
  "title": "The Matrix",
  "director": "Lana Wachowski",
  "year": 1999,
  "rating": 8.7,
  "genres": ["sci-fi", "action"],
  "watched": true
}
```

**Example Response:**

```json
{
  "id": 5,
  "title": "The Matrix",
  "director": "Lana Wachowski",
  "year": 1999,
  "rating": 8.7,
  "genres": ["sci-fi", "action"],
  "watched": true
}
```

### 7. Update a Movie

**Request:**

```http
PATCH /movies/1
```

**Request Body:**

```json
{
  "watched": true,
  "rating": 9.2
}
```

Only the provided fields will be updated.

### 8. Delete a Movie

**Request:**

```http
DELETE /movies/1
```

Deletes the movie with ID `1`.

A successful deletion returns HTTP status code `204 No Content`.

### 9. Get Movie Statistics

**Request:**

```http
GET /stats
```

**Example Response:**

```json
{
  "total": 4,
  "watched": 2,
  "by_genre": {
    "sci-fi": 2,
    "thriller": 2,
    "drama": 2,
    "action": 1,
    "crime": 1
  }
}
```

## Data Validation

This project uses Pydantic models to validate incoming movie data.

The `Movie` model defines the required fields:

| Field | Data Type | Description |
|---|---|---|
| title | string | Movie title |
| director | string | Director's name |
| year | integer | Release year |
| rating | float | Movie rating (0–10) |
| genres | list of strings | Movie genres |
| watched | boolean | Whether the movie has been watched |

The rating field also has validation to ensure its value stays between 0 and 10.

## Error Handling

The API uses FastAPI's `HTTPException` to return appropriate HTTP errors.

| Status Code | Meaning | Example |
|---|---|---|
| 200 | OK | Movie retrieved successfully |
| 201 | Created | New movie added |
| 204 | No Content | Movie deleted successfully |
| 404 | Not Found | Movie does not exist |
| 409 | Conflict | Movie already exists |
| 422 | Validation Error | Invalid request data |

## Important Note About Data Storage

Currently, this project stores movie information in a Python list.

This means the data is stored in memory rather than a permanent database.

**As a result:**

- Adding a movie through a POST request updates the in-memory list.
- Updating or deleting a movie changes the in-memory data.
- Restarting the server resets the movie collection to its original hardcoded data.

A database such as SQLite or PostgreSQL can be integrated in the future to provide permanent data storage.

## Learning Objectives

This project is useful for practising:

1. Python variables, lists, dictionaries, loops, and functions.
2. FastAPI application setup.
3. HTTP methods: GET, POST, PATCH, and DELETE.
4. Path parameters and query parameters.
5. Pydantic models and data validation.
6. CRUD operations.
7. Error handling using HTTP exceptions.
8. API testing with Postman and Swagger UI.
9. Python project management using `uv`.

## Future Improvements

Some features that can be added in the future:

- Integrate SQLite or PostgreSQL for permanent storage.
- Add user authentication.
- Add movie reviews and descriptions.
- Filter movies by watched status.
- Sort movies by rating or release year.
- Add pagination.
- Add automated tests using Pytest.

## Author

Created as a Python and FastAPI learning project.

---

**Happy Coding!** 🎬🐍