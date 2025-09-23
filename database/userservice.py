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
def save_user_answer_db(uid, qid, user_answer):
    with next(get_db()) as db:
        exact_question = db.query(Question).filter_by(id=qid).first()
        if exact_question:
            if exact_question.correct_answer == user_answer:
                correctness = True
            else:
                correctness = False
            user_answer_db = UserAnswer(uid=uid, qid=qid,
                                        correctenss=correctness, uanswer=user_answer)
            db.add(user_answer_db)
            if correctness:
                user_result = db.query(Result).filter_by(uid=uid).first()
                if user_result:
                    user_result.correct_answers += 1
                else:
                    new_result = Result(uid=uid, correct_answers=1)
                    db.add(new_result)
                return True
            db.commit()
        return False


# Функция для получение результата определенного пользователя
def get_exact_user_result(uid):
    with next(get_db()) as db:
        exact_result = db.query(Result).filter_by(id=uid).first()
        if exact_result:
            return exact_result
        return False
