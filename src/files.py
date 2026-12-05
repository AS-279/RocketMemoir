from pathlib import Path
import accounts
import random
from tkinter import filedialog
file_limit = 3
folder_path = Path('FL')
FILE_SIZELIMIT = 2000*10
FILE_CONTENTLIMIT = 60



def PublicFiles():
    global folder_path
    guestfiles = folder_path.glob('g_*.txt')
    for file in guestfiles:
        if file.stat().st_size >= FILE_SIZELIMIT:
            print(f"{file} exceeds size limit of {FILE_SIZELIMIT // 1024} kilobytes")
            continue
        
        rawBytes = file.read_bytes()
        text = rawBytes.decode('utf-8')
        text = " ".join(text.split())

        if len(text) < FILE_CONTENTLIMIT:
            print(f"{file} content size is too small.")
            continue

        existing = accounts.cursor.execute(
            "SELECT file_owner FROM file_info WHERE file_name = ?",
            (file.stem,),
        ).fetchone()

        #So public files can be updated if someone changes the content of them, As of right now user files are SOL tho and must be deleted lol
        if existing and existing[0] == "ALL":
            accounts.cursor.execute(
                """UPDATE file_info
                   SET file_path = ?, file_content = ?
                   WHERE file_name = ? AND file_owner = 'ALL'""",
                (str(folder_path), text, file.stem),
            )
            accounts.db.commit()
            continue
        if existing:
            print("File already exists")
            continue

        accounts.save_FileInfo(str(folder_path), file.stem, text, "ALL")
            
    pub_files = accounts.cursor.execute("SELECT file_name FROM file_info WHERE file_owner = 'ALL'").fetchall()
    return [file[0] for file in pub_files]
        
        

#extrapolate file info from the file path and return the content of the file if it meets the size and content requirements.
def extrap_file_info(file_path):

    path=Path(file_path)

    ##stat.st_size is the byte size of file.
    if path.stat().st_size >= FILE_SIZELIMIT:
     return 1
     
    rawBytes = path.read_bytes()
    text = rawBytes.decode('utf-8')
    text = " ".join(text.split())

    if len(text) < FILE_CONTENTLIMIT:
        return 2
    return text

def pickRandomExerpt(content, PassageLength):
    words = content.split()
    if len(words) < PassageLength:
        return " ".join(words)
    
    start = random.randint(0, len(words) - PassageLength)
    excerpt = " ".join(words[start:start + PassageLength])
    return excerpt
    

def Check_Exists(file_name):
    check = accounts.cursor.execute("SELECT file_name FROM file_info WHERE file_name = ?", (file_name,)).fetchall()
    return bool(check)


#reset public files incase one of them got deleted or updated.
def clear_pubFiles():
    accounts.cursor.execute(
        """DELETE FROM user_file_scores
           WHERE file_name IN (
               SELECT file_name FROM file_info WHERE file_owner = 'ALL'
           )"""
    )
    accounts.cursor.execute("DELETE FROM file_info WHERE file_owner = 'ALL'")
    accounts.db.commit()



#IDEA: Function searches the tables for a specific file under the user. 
def file_search(f, u)->int:
    file_owner = accounts.cursor.execute("SELECT file_name FROM file_info WHERE file_owner = ? AND file_name = ?", (u,f)).fetchall()
    if bool(file_owner):
        return 0
    else:
        print("No such file found under this user.")
        return 1






