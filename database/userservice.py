from database.models import User, UserAnswer, Question, Result
from database import get_db


def create_user_db(name, phone_number, level="easy"):
    with next(get_db()) as db:
        new_user = User(name=name, phone_number=phone_number,
                        level=level)
        db.add(new_user)
        db.commit()
        return True


def get_all_users_db():
    with next(get_db()) as db:
        all_users = db.query(User).all()  # (User(...), )
        return all_users


def get_exact_user_db(uid):
    with next(get_db()) as db:
        exact_user = db.query(User).filter_by(id=uid).first()
        if exact_user:
            return exact_user
        return False

# Функция для ответа пользователя

# Функция для получение результата определенного пользователя
