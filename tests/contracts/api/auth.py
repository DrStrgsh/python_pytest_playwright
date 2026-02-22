from pydantic import AliasChoices, BaseModel, ConfigDict, Field


class _ContractBase(BaseModel):
    model_config = ConfigDict(extra="allow")


class LoginResponse(_ContractBase):
    id: int
    username: str
    accessToken: str | None = Field(default=None, validation_alias=AliasChoices("accessToken", "token"))
    refreshToken: str | None = Field(default=None, validation_alias="refreshToken")


class AuthMeResponse(_ContractBase):
    id: int
    username: str
    email: str | None = None
    firstName: str | None = None
    lastName: str | None = None
