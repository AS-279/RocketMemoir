import sqlite3
import bcrypt

AccountLim = 2
FileLimit = 3


info_tables = [
    """CREATE TABLE IF NOT EXISTS users (
        username   TEXT PRIMARY KEY DEFAULT 'ALL',
        pw_hashed  BLOB NOT NULL
    );""",

    """CREATE TABLE IF NOT EXISTS file_info (
        file_path          TEXT NOT NULL,
        file_name          TEXT UNIQUE,
        file_content       TEXT NOT NULL,
        file_id            INT PRIMARY KEY,
        file_scores        DOUBLE,
        file_error         DOUBLE,
        file_locked        INTEGER NOT NULL DEFAULT 1,
        file_owner         TEXT DEFAULT 'ALL',
        CONSTRAINT fk_owner
        FOREIGN KEY(file_owner)
        REFERENCES users(username)
        ON DELETE CASCADE
    );"""  
]



db = sqlite3.connect("info.db")
cursor = db.cursor()


for tables in info_tables:
    cursor.execute(tables)




def save_FileInfo(file_path, file_name, file_content, user):
    cursor.execute(
        """INSERT INTO file_info (file_path, file_name, file_content, file_owner, file_scores, file_error) VALUES(?,?,?,?,NULL,NULL)""",
        (file_path, file_name, file_content, user),
    )
    cursor.connection.commit()


def save_file_scores(file_name, wpm, error_rate):
    cursor.execute(
        "UPDATE file_info SET file_scores = ?, file_error = ? WHERE file_name = ?",
        (wpm, error_rate, file_name),
    )
    db.commit()
    return True


def get_user_file_scores(user):
    return cursor.execute(
        """SELECT file_name, file_scores, file_error, file_locked, file_owner
           FROM file_info
           WHERE file_owner = ? OR file_owner = 'ALL'
           ORDER BY file_name""",
        (user,),
    ).fetchall()


def get_accessible_files(user):
    if user is None:
        rows = cursor.execute("SELECT file_name FROM file_info WHERE file_owner = 'ALL' ORDER BY file_name").fetchall()
    else:
        rows = cursor.execute("""SELECT file_name FROM file_info WHERE file_owner = 'ALL' OR file_owner = ? OR file_locked = 0 ORDER BY file_name""",(user,),).fetchall()
    return [row[0] for row in rows]


def can_access_file(user, file_name):
    return cursor.execute("""SELECT 1 FROM file_info   
    WHERE file_name = ?     
    AND (file_owner = 'ALL' OR file_owner = ? OR (file_locked = 0 AND ? 
    IS NOT NULL))""",(file_name, user, user),
    ).fetchone() is not None


def set_file_locked(file_name, user, locked):
    cursor.execute(
        """UPDATE file_info SET file_locked = ?
           WHERE file_name = ? AND file_owner = ?""",
        (int(locked), file_name, user),
    )
    if cursor.rowcount != 1:
        return False
    db.commit()
    return True


def delUser(u) -> int:
        cursor.execute("DELETE FROM users WHERE username = ?", (u,))
        cursor.execute("DELETE FROM file_info WHERE file_owner = ?", (u,))
        cursor.connection.commit()
        return 0


def reg_att(u,p)->int:
    hashed_pw = bcrypt.hashpw(p.encode(), bcrypt.gensalt())
    Exist1 = cursor.execute("SELECT username FROM users WHERE username = ?",(u,)).fetchone()
    limit = cursor.execute("SELECT COUNT(*) FROM users").fetchone()

    if (bool(Exist1)):
        return 1
    elif limit[0] == AccountLim:
        return 2
    else:
        cursor.execute("INSERT INTO users VALUES(?,?)", (u, hashed_pw))
        cursor.connection.commit()
        return 0


def attempt_login(u,p):
    ret_info = cursor.execute("SELECT pw_hashed FROM users WHERE username = ?", (u,)).fetchone()
    return bool(ret_info) and bcrypt.checkpw(p.encode(), ret_info[0])
