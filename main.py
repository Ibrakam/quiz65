from fastapi import FastAPI
from database import Base, engine
from api.user import user_router


app = FastAPI(docs_url="/")
Base.metadata.create_all(engine)

app.include_router(user_router)




"""
Все методы для sqlalchemy



class Table():
    id
    name
    number
    status
    
db = next(get_db())

Добавление в бд
new_table = Table(name=name, number=number)
db.add(new_table)
db.commit()

Получение всех данных в бд
all_table = db.query(Table).all()
all_work_status_table = db.query(Table).filter_by(status="work").all()

Получение определенных данных
exact_table = db.query(Table).filter_by(id=1).first()

Изменение данных
update_to_table = db.query(Table).filter_by(id=1).first()
update_to_table.name = "qqeqe"
db.commit()

Удаление данных
1 способ
delete_to_table = db.query(Table).filter_by(id=1).first().delete()
db.commit()

2 способ
delete_to_table = db.query(Table).filter_by(id=1).first()
db.delete(delete_to_table)
db.commit()




"""