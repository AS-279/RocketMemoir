from pathlib import Path
import accounts


obj_files = []
folder_path = Path('FL')
test_file = [file.name for file in folder_path.glob('*.txt')]


class sess_file():
    def __init__(self, name, owner, location):
        self.name = name
        self.owner = owner
        self.location = location

LoadedFile = []

god = open(folder_path.joinpath(test_file[0]),"r")
content = god.read()
print(content)
god.close()
default_sessfiles = {}

