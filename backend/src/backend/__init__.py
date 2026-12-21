from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None) -> dict[str, int | str | None]:
    return {"item_id": item_id, "q": q}


def main() -> None:
    import uvicorn

    HOST = "127.0.0.1"
    PORT = 8080
    DEBUG = True

    uvicorn.run(app=app, host=HOST, port=PORT, reload=DEBUG)

    print(f"App is running at http://{HOST}:{PORT}")
