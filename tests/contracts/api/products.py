from pydantic import BaseModel, ConfigDict


class _ContractBase(BaseModel):
    model_config = ConfigDict(extra="allow")


class Product(_ContractBase):
    id: int
    title: str
    price: float


class ProductsResponse(_ContractBase):
    products: list[Product]
    total: int
    skip: int
    limit: int
