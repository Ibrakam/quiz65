from database import get_db
from database.models import Question, Result


# Добавление вопроса
# Добавление вопроса
def create_question_db(question, v1, v2, v3, v4, correct_answer, level="easy", timer=30):
    with next(get_db()) as db:
        new_question = Question(
            question=question,
            v1=v1,
            v2=v2,
            v3=v3,
            v4=v4,
            correct_answers=correct_answer,
            level=level,
            timer=timer
        )
        db.add(new_question)
        db.commit()
        return new_question


# Функция для получения первых 20 вопросов
def get_first_20_questions_db():
    with next(get_db()) as db:
        questions = db.query(Question).limit(20).all()
        return questions


# Функция для получения топ 10 пользователей которые отвечают на вопрос
def get_top_10_users_db():
    with next(get_db()) as db:
        top_users = db.query(Result.uid).order_by(Result.correct_answers.desc())
        return top_users




# Функция для получение первых 20 вопросов

# Функция для получение топ 10 пользователей
