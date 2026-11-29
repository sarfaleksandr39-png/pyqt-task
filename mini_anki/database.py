import sqlite3
import hashlib
import secrets
from datetime import date, datetime, timedelta

from sm_2 import Scheduler, Card

database = 'anki_cardsss.db'
con = sqlite3.connect(database)
cur = con.cursor()

scheduler = Scheduler()

def init_db():
    """Создаёт таблицы users, cards, counter при первом запуске"""

    cur.executescript("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        login TEXT UNIQUE NOT NULL,
        salt BLOB NOT NULL,
        pw BLOB NOT NULL,
        streak INTEGER DEFAULT 0,
        level INTEGER DEFAULT 1,
        level_progress INTEGER DEFAULT 0,
        last_day TEXT
    );
    CREATE TABLE IF NOT EXISTS cards(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        front TEXT NOT NULL,
        back TEXT NOT NULL,
        image TEXT NOT NULL,
        interval INTEGER DEFAULT 0,
        ease REAL DEFAULT 2.5,
        due TEXT NOT NULL,
        repetitions INTEGER DEFAULT 0,
        review_today INTEGER DEFAULT 0,
        UNIQUE(user_id, front)
    );
    CREATE TABLE IF NOT EXISTS counter(
    max INTEGER DEFAULT 1
    );
    """)
    con.commit()

def database_sign_up(username, password, salt):
    """Регистрируем пользователя (логин, пароль, соль)"""

    try:
        cur.execute("INSERT INTO users (login, pw, salt) VALUES (?, ?, ?)",
                    (username, password, salt))
        con.commit()
        return True
    except sqlite3.IntegrityError:
        return False

def database_sign_in(username, password):
    """Проверяет логин/пароль через PBKDF2 и соль"""

    cur.execute("SELECT salt, pw FROM Users WHERE login = ?", (username,))
    result = cur.fetchone()

    if not result:
        return False

    initial_salt = bytes.fromhex(result[0])

    hash = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), initial_salt, 1000000)
    new_hash = hash.hex()

    return secrets.compare_digest(new_hash, result[1])

def database_create_table(login):
    """Возвращает front, back, image, due всех карточек пользователя"""

    results = cur.execute("""SELECT cards.front, cards.back, cards.image, cards.due FROM cards 
                          JOIN users ON cards.user_id = users.id WHERE users.login = ?""", (login,)
    ).fetchall()
    return results

def database_different_users(login):
    """Возвращает строку пользователя (streak, level, progress)"""

    results = cur.execute("""SELECT * FROM Users WHERE login = ?""", (login,)).fetchone()
    return results

def cards_id(login):
    """Возвращает id пользователя по логину"""

    result = cur.execute(
        "SELECT id FROM Users WHERE login = ?",
        (login,)
    ).fetchone()
    return result[0]

def database_add(id, front, back):
    """Добавляет карточку"""

    cur.execute("""INSERT OR IGNORE INTO cards(user_id, front, back, image, due) VALUES(?,?,?,?, ?)""",
        (id, front, back, "", date.today().isoformat()))
    con.commit()
    return cur.rowcount > 0

def database_export_cards(id):
    """Возвращает front и back всех карточек для экспорта"""

    results = cur.execute("""SELECT front, back FROM Cards WHERE user_id = ?""", (id,)).fetchall()
    return results

def database_delete_cards(id, front):
    """Удаляет карточку по user_id и front"""

    cur.execute("""DELETE FROM Cards WHERE user_id = ? AND front = ?""", (id, front))
    con.commit()

def database_edit_card(id, front, new_front, new_back):
    """Обновляет front и back карточки"""

    cur.execute("""UPDATE Cards SET front = ?, back = ? WHERE user_id = ? AND front = ?""", (new_front, new_back, id, front))
    con.commit()

def database_attach_image(id, front, image):
    """Прикрепляет путь к картинке у карточки"""

    cur.execute("""UPDATE Cards SET image = ? WHERE user_id = ? AND front = ?""", (image, id, front))
    con.commit()

def database_not_attach_image(id, front):
    """Убирает картинку у карточки и возвращает старый путь"""

    result = cur.execute("""SELECT image FROM Cards WHERE user_id = ? AND front = ?""", (id, front)).fetchone()
    cur.execute("""UPDATE Cards SET image = '' WHERE user_id = ? AND front = ?""", (id, front))
    con.commit()
    return result

def maximum():
    """Возвращает следующий номер для имени файла картинки"""

    result = cur.execute("""SELECT max FROM Counter""").fetchone()
    cur.execute("""UPDATE Counter SET max = max + 1""")
    con.commit()
    return result

def database_cards_today(id):
    """Возвращает карточки, которые нужно повторить сегодня"""

    results = cur.execute("""SELECT front, back, image FROM Cards 
    WHERE user_id = ? AND due <= ?
    ORDER BY review_today ASC, front ASC""", (id, date.today().isoformat())).fetchall()
    return results

def database_assess_card(id, front, assessment):
    """Пересчитывает due через sm_2 и сохраняет оценку"""

    result = cur.execute(
        """SELECT interval, ease, repetitions FROM Cards 
        WHERE user_id = ? AND front = ?""", (id, front)
    ).fetchone()

    current_card = Card(
        n=result[2],
        EF=result[1],
        I=result[0],
        due=datetime.now().astimezone()
    )

    update_card, _ = scheduler.review_card(current_card, assessment)

    new_due = update_card.due.date().isoformat()

    if assessment in (0, 3):
        review_today = 1
    else:
        review_today = 0

    cur.execute(
        """UPDATE Cards SET interval = ?, ease = ?, repetitions = ?, due = ?, review_today = ?
        WHERE user_id = ? AND front = ?""",
        (update_card.I, update_card.EF, update_card.n, new_due, review_today, id, front)
    )
    con.commit()

def database_streak_changer(login):
    """Обновляет streak при занятии (сегодня/вчера/пропуск)"""

    results = cur.execute("""SELECT streak, last_day FROM Users WHERE login = ?""", (login,)).fetchone()

    if results[1] is None:
        new_streak = 0
        new_last_day = (date.today() - timedelta(days=1)).isoformat()
    elif results[1] == date.today().isoformat():
        new_streak = results[0]
        new_last_day = date.today().isoformat()
    elif results[1] == (date.today() - timedelta(days=1)).isoformat():
        new_streak = results[0] + 1
        new_last_day = date.today().isoformat()
    elif results[1] <= (date.today() - timedelta(days=2)).isoformat():
        new_streak = 0
        new_last_day = date.today().isoformat()

    cur.execute("""UPDATE Users SET streak = ?, last_day = ? WHERE login = ?""", (new_streak, new_last_day, login))
    con.commit()

def database_streak_changer_init(login):
    """Инициализирует streak при запуске окна"""

    results = cur.execute("""SELECT streak, last_day FROM Users WHERE login = ?""", (login,)).fetchone()

    if results[1] is None:
        new_streak = 0
        new_last_day = (date.today() - timedelta(days=1)).isoformat()
    elif results[1] <= (date.today() - timedelta(days=2)).isoformat():
        new_streak = 0
        new_last_day = results[1]
    elif True:
        new_streak = results[0]
        new_last_day = results[1]
    cur.execute("""UPDATE Users SET streak = ?, last_day = ? WHERE login = ?""", (new_streak, new_last_day, login))
    con.commit()

def database_level(login):
    """Повышает уровень, если прогресс достиг порога"""

    results = cur.execute(
        "SELECT level, level_progress FROM Users WHERE login = ?", (login,)).fetchone()
    
    if not results:
        return False
        
    current_level = results[0]
    current_progress = results[1]
    
    new_level_progress = current_progress + 1
    new_level = current_level
    
    if new_level_progress >= current_level * 10:
        new_level = current_level + 1
        new_level_progress = 0
        level_up = True
    else:
        level_up = False
        
    cur.execute(
        "UPDATE Users SET level = ?, level_progress = ? WHERE login = ?", 
        (new_level, new_level_progress, login)
    )
    con.commit()
    
    return level_up

def database_games(id):
    """Возвращает front и back всех карточек (для игр)"""

    results = cur.execute("""SELECT front, back FROM Cards WHERE user_id = ?""", (id,)).fetchall()
    return results

def database_match_game(id):
    """Возвращает front и back всех карточек для игры Match"""

    results = cur.execute("""SELECT front, back FROM cards WHERE user_id = ?""", (id,)).fetchall()
    return results
