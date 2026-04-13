from fastapi import FastAPI, HTTPException, Response
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.exceptions import CustomExceptionA, CustomExceptionB
from app.schemas import ApiError, UserIn, UserOut, ValidatedUser
from app.storage import db, next_user_id

app = FastAPI(title="KR4 FastAPI")

AVAILABLE_RESOURCES = {1: "exists", 2: "exists"}


@app.exception_handler(CustomExceptionA)
async def custom_exception_a_handler(_, exc: CustomExceptionA) -> JSONResponse:
    return JSONResponse(
        status_code=exc.status_code,
        content=ApiError(error=exc.error_code, message=exc.message).model_dump(),
    )


@app.exception_handler(CustomExceptionB)
async def custom_exception_b_handler(_, exc: CustomExceptionB) -> JSONResponse:
    return JSONResponse(
        status_code=exc.status_code,
        content=ApiError(error=exc.error_code, message=exc.message).model_dump(),
    )


@app.exception_handler(RequestValidationError)
async def request_validation_exception_handler(_, exc: RequestValidationError) -> JSONResponse:
    return JSONResponse(
        status_code=422,
        content=ApiError(
            error="VALIDATION_ERROR",
            message="Ошибка валидации входных данных",
            details=exc.errors(),
        ).model_dump(),
    )


@app.exception_handler(HTTPException)
async def http_exception_handler(_, exc: HTTPException) -> JSONResponse:
    return JSONResponse(
        status_code=exc.status_code,
        content=ApiError(error="HTTP_ERROR", message=str(exc.detail)).model_dump(),
    )


@app.get("/error/a")
def raise_custom_a(allow: bool = False) -> dict:
    if not allow:
        raise CustomExceptionA()
    return {"status": "ok"}


@app.get("/error/b/{resource_id}")
def raise_custom_b(resource_id: int) -> dict:
    if resource_id not in AVAILABLE_RESOURCES:
        raise CustomExceptionB()
    return {"resource_id": resource_id, "status": "found"}


@app.post("/validate-user")
def validate_user(user: ValidatedUser) -> dict:
    return {"status": "accepted", "user": user.model_dump()}


@app.post("/users", response_model=UserOut, status_code=201)
def create_user(user: UserIn) -> dict:
    user_id = next_user_id()
    db[user_id] = user.model_dump()
    return {"id": user_id, **db[user_id]}


@app.get("/users/{user_id}", response_model=UserOut)
def get_user(user_id: int) -> dict:
    if user_id not in db:
        raise HTTPException(status_code=404, detail="User not found")
    return {"id": user_id, **db[user_id]}


@app.delete("/users/{user_id}", status_code=204)
def delete_user(user_id: int) -> Response:
    if db.pop(user_id, None) is None:
        raise HTTPException(status_code=404, detail="User not found")
    return Response(status_code=204)

