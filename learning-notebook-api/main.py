from fastapi import FastAPI


app = FastAPI()


notes = [
    {
        "id": 1,
        "term": "variable",
        "definition": "A name that stores a value.",
        "js_equivalent": "let / const",
        "tags": ["python", "basics"],
        "learned": True,
    },
    {
        "id": 2,
        "term": "list",
        "definition": "An ordered collection of values.",
        "js_equivalent": "Array",
        "tags": ["python", "data"],
        "learned": True,
    },
    {
        "id": 3,
        "term": "dict",
        "definition": "Key-value pairs, like a JavaScript object.",
        "js_equivalent": "Object",
        "tags": ["python", "data"],
        "learned": False,
    },
    {
        "id": 4,
        "term": "function",
        "definition": "A reusable block of code defined with def.",
        "js_equivalent": "function",
        "tags": ["python", "basics"],
        "learned": False,
    },
]


@app.get("/")
def root():
    return {"message": "API is running."}


@app.get("/terms/{term_id}")
def get_term(term_id: int):
    for note in notes:
        if note["id"] == term_id:
            return note
    return {"message" : "Term not found"}



@app.get("/terms")
def get_terms(tag: str | None = None, q: str | None = None):
    
    
    results = []

    for note in notes:

        if tag and tag not in note["tags"]:
            continue

        if q and q.lower() not in note["term"].lower():
            continue

        results.append(note)

    return results