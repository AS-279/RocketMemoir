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
    );""",

    """CREATE TABLE IF NOT EXISTS user_file_scores (
        username   TEXT NOT NULL,
        file_name  TEXT NOT NULL,
        wpm        DOUBLE NOT NULL,
        error_rate DOUBLE NOT NULL,
        PRIMARY KEY (username, file_name)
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


def saveScores(username, file_name, wpm, error_rate):
    file_exists = cursor.execute(
        "SELECT 1 FROM file_info WHERE file_name = ?",
        (file_name,),
    ).fetchone()
    if file_exists is None:
        return -1

    existing_score = cursor.execute(
        """SELECT wpm FROM user_file_scores
           WHERE username = ? AND file_name = ?""",
        (username, file_name),
    ).fetchone()
    if existing_score is not None and wpm <= existing_score[0]:
        return 1  # Score not saved because it is not higher than the existing score

    cursor.execute(
        """INSERT INTO user_file_scores (username, file_name, wpm, error_rate)
           VALUES (?, ?, ?, ?)
           ON CONFLICT (username, file_name)
           DO UPDATE SET wpm = excluded.wpm, error_rate = excluded.error_rate""",
        (username, file_name, wpm, error_rate),
    )
    db.commit()
    return 0


def getFileScores(user):
    return cursor.execute(
        """SELECT file_info.file_name, user_file_scores.wpm,
                  user_file_scores.error_rate, file_info.file_locked,
                  file_info.file_owner
           FROM file_info
           LEFT JOIN user_file_scores
             ON user_file_scores.file_name = file_info.file_name
            AND user_file_scores.username = ?
           WHERE file_info.file_owner = ? OR file_info.file_owner = 'ALL'
           ORDER BY file_info.file_name""",
        (user, user),
    ).fetchall()


def getAccessibleFileScores(user):
    if user is None:
        return cursor.execute(
            """SELECT file_info.file_name, user_file_scores.wpm,
                      user_file_scores.error_rate
               FROM file_info
               LEFT JOIN user_file_scores
                 ON user_file_scores.file_name = file_info.file_name
                AND user_file_scores.username = ?
               WHERE file_info.file_owner = 'ALL'
               ORDER BY file_info.file_name""",
            (user,),
        ).fetchall()

    return cursor.execute(
        """SELECT file_info.file_name, user_file_scores.wpm,
                  user_file_scores.error_rate
           FROM file_info
           LEFT JOIN user_file_scores
             ON user_file_scores.file_name = file_info.file_name
            AND user_file_scores.username = ?
           WHERE file_info.file_owner = 'ALL'
              OR file_info.file_owner = ?
              OR file_info.file_locked = 0
           ORDER BY file_info.file_name""",
        (user, user),
    ).fetchall()


def IF_CanAccessfile(user, file_name):
    return cursor.execute("""SELECT 1 FROM file_info   
    WHERE file_name = ?     
    AND (file_owner = 'ALL' OR file_owner = ? OR (file_locked = 0 AND ? 
    IS NOT NULL))""",(file_name, user, user)
    ).fetchone() is not None


def LockFile(file_name, user, locked):
    cursor.execute(
        """UPDATE file_info SET file_locked = ?
           WHERE file_name = ? AND file_owner = ?""",
        (int(locked), file_name, user)
    )
    if cursor.rowcount != 1:
        return False
    db.commit()
    return True


def delUser(u) -> int:
    cursor.execute(
        """DELETE FROM user_file_scores
           WHERE username = ?
              OR file_name IN (
                  SELECT file_name FROM file_info WHERE file_owner = ?
              )""",
        (u, u),
    )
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
