from pathlib import Path
import accounts

file_limit = 5
loaded_files_for_user = []
folder_path = Path('FL')
test_file = [file.name for file in folder_path.glob('*.txt')]



#IDEA: Function searches the tables for all files under the user. 
def file_allowance(f, u)->int:
    file_owner = accounts.cursor.execute("SELECT file_name FROM file_info WHERE file_owner = ? AND file_name = ?", (u,f)).fetchall()
    if bool(file_owner):
        return 0
    else:
        print("No such file found under this user, presumedly")
        return 1

    
    



#logic that's going to be useful later
#god = open(folder_path.joinpath(test_file[0]),"r")
#content = god.read()
#print(content)
#god.close()


default_sessfiles = [file.name for file in folder_path.glob('*.txt')]

