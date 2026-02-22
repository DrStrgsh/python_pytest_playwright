from pydantic import BaseModel, ConfigDict


class _ContractBase(BaseModel):
    model_config = ConfigDict(extra="allow")


class CreateUser(_ContractBase):
    id: int
    username: str
    firstName: str | None = None
    lastName: str | None = None
    age: int | None = None


class User(_ContractBase):
    id: int
    username: str
    firstName: str | None = None
    lastName: str | None = None
    email: str | None = None


class UsersResponse(_ContractBase):
    users: list[User]
    total: int
    skip: int
    limit: int
