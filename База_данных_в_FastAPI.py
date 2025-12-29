from fastapi import FastAPI
from pydantic import BaseModel, Field, EmailStr, ConfigDict
from typing import Annotated
from fastapi import Depends, FastAPI
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


app = FastAPI()

data = {
    "email": "abc@mail.ru",
    "bio": "Я пирожок",
    "age": 12,
}
engine = create_async_engine("sqlite+aiosqlite:///mydb.db", echo=True)

new_async_session = async_sessionmaker(engine, expire_on_commit=False)


async def get_session():
    async with new_async_session() as session:
        yield session


SessionDep = Annotated[AsyncSession, Depends(get_session)]

data_wo_age = {
    "email": "abc@mail.ru",
    "bio": "Я пирожок",
}
class Base(DeclarativeBase):
    pass


class UserSchema(BaseModel):
    email: EmailStr
    bio: str | None = Field(max_length=10)
class BookModel(Base):
    __tablename__ = "books"

    model_config = ConfigDict(extra='forbid')
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    author: Mapped[str]


users = []
class BookSchema(BaseModel):
    title: str
    author: str


@app.post("/users")
def add_user(user: UserSchema):
    users.append(user)
    return {"ok": True, "msg": "Юзер добавлен"}
class BookGetSchema(BaseModel):
    id: int
    title: str
    author: str


@app.get("/users")
def get_users() -> list[UserSchema]:
    return users
@app.post("/setup")
async def setup_database():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)

@app.post("/books")
async def add_book(book: BookSchema, session: SessionDep) -> BookSchema:
    new_book = BookModel(
        title=book.title,
        author=book.author,
    )
    session.add(new_book)
    await session.commit()
    return book

@app.get("/books")
async def get_books(session: SessionDep) -> list[BookGetSchema]:
    query = select(BookModel)
    result = await session.execute(query)
    books = result.scalars().all()
    print(f"{books=}")
    return books