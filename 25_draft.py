import sqlite3
import traceback


def get_result(name):
    try:
        con = sqlite3.connect(name)
        cur = con.cursor()
        cur.execute("""UPDATE Films SET duration = duration // 3
        WHERE year = 1973""")
        con.commit()
        con.close()
    except Exception as e:
        print("ОШИБКА:", repr(e))
        traceback.print_exc()
        raise

print(get_result('films_db.sqlite'))