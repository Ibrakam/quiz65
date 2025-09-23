from fastapi import APIRouter
from database.userservice import (get_exact_user_result, get_exact_user_db,
                                  get_all_users_db, create_user_db, save_user_answer_db)

user_router = APIRouter(prefix="/user", tags=["User API"])


@user_router.post("/create_user")
async def create_user_api(name: str, phone_number: str, level: str = "easy"):
    result = create_user_db(name, phone_number, level)
    if result:
        return {"status": 1, "message": result}
    return {"status": 0, "message": "ERROR"}


@user_router.get("/get_all_users")
async def get_all_users_api():
    result = get_all_users_db()
    return result
