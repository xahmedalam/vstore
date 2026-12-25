from contextlib import asynccontextmanager

from fastapi import FastAPI
from pwdlib import PasswordHash
from sqlmodel.ext.asyncio.session import AsyncSession

from .database import UserModel, async_engine, init_db

password_hasher = PasswordHash.recommended()


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield
    await async_engine.dispose()


app = FastAPI(lifespan=lifespan)


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None) -> dict[str, int | str | None]:
    return {"item_id": item_id, "q": q}


@app.post("/create-user")
async def create_user(user: UserModel):
    password_hash = password_hasher.hash(user.password_hash)

    u = UserModel(
        name=user.name,
        email=user.email,
        password_hash=password_hash,
    )

    async with AsyncSession(async_engine, expire_on_commit=False) as session:
        session.add(u)
        await session.commit()
        await session.refresh(u)

    return u.model_dump()


def main() -> None:
    import uvicorn

    HOST = "127.0.0.1"
    PORT = 8080
    DEBUG = True

    uvicorn.run(app=app, host=HOST, port=PORT, reload=DEBUG)

    print(f"App is running on http://{HOST}:{PORT}")
