from pydantic import BaseModel, Field, EmailStr


class StudentCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    age: int = Field(gt=0, lt=100)
    email: EmailStr
    course: str = Field(min_length=2, max_length=100)


class StudentResponse(BaseModel):
    id: int
    name: str
    age: int
    email: EmailStr
    course: str

    class Config:
        from_attributes = True


class StudentUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=100)
    age: int | None = Field(default=None, gt=0, lt=100)
    email: EmailStr | None = None
    course: str | None = Field(default=None, min_length=2, max_length=100)
