from app import app
from models import db, Session
with app.app_context():
    db.create_all()
    if Session.query.count() == 0:
        db.session.add(Session(movie_title="Дюна: Частина друга"))
        db.session.add(Session(movie_title="Дедпул і Росомаха"))
        db.session.add(Session(movie_title="Початок (Inception)"))
        db.session.commit()
        print("Базу даних створено та наповнено сеансами!")
    else:
        print("База даних вже існує.")