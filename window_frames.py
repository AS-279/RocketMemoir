import customtkinter as ct
import files, accounts, session
import random, time
from CTkMessagebox import CTkMessagebox as mb 

ct.set_appearance_mode("System")
ct.set_default_color_theme("green")
color_list = ["#13cb19", "#7f0fa8", "#f29ef7", "#0baff9", "#851933", "#d6d0ea", "#ec1364"]

#----Frames
class login_frame(ct.CTkFrame):
    def __init__(self, root, current_usr, loginCommand, logoutCommand, openAccountCommand):
        super().__init__(root, fg_color=None)
        self.loginCommand = loginCommand
        self.logoutCommand = logoutCommand
        self.openAccountCommand = openAccountCommand
        self.userLabel = ct.CTkLabel(self, text="Hello Guest!")
        self.AccountButton = ct.CTkButton(self, width=20, height=20, text=f"{current_usr}", command=self.openAccountCommand)

        if current_usr is None:
            #aka If no user is logged in, display--
            self.loginButton = ct.CTkButton(self, width=20, height=20, bg_color="transparent", text="Login", command=self.loginCommand)
            self.loginButton.pack(side="left")
            self.userLabel.pack(side="left", padx=10)
            self.AccountButton.pack_forget()
        else:
            #aka if a user is currently logged in, display--
            #self.userLabel = ct.CTkLabel(self, text=f"Hello {current_usr}!")
            self.userLabel.pack_forget()
            self.AccountButton.pack(side="left", padx=10)
            self.loginButton = ct.CTkButton(self, width=20,
                                             height=20, 
                                             fg_color="#D9534F", 
                                             hover_color="#C9302C", 
                                             text="Logout", 
                                             command=self.logoutCommand)
            self.loginButton.pack(side="left", padx=10)
              

class MW_fileFrame(ct.CTkScrollableFrame):
    def __init__(self, root, current_usr, current_Files, openCommand):
        super().__init__(root, label_text="Available Files", label_anchor="n")
        self.openCommand = openCommand
        self.current_usr = current_usr  
        self.current_Files = current_Files

        if current_usr is not None:
            self.current_Files = [files for filelist in self.current_Files for files in filelist]

        for file in self.current_Files:
            file_button = ct.CTkButton(self, text=file, command=openCommand)
            file_button.pack(pady=5, padx=10, fill="x")


class AC_fileFrame(ct.CTkScrollableFrame):
    def __init__(self, root, current_usr, current_Files, openCommand):
        super().__init__(root, label_text=f"{current_usr}'s Files", label_anchor="n")
        self.openCommand = openCommand
        self.current_usr = current_usr  
        self.current_Files = current_Files

        for file in self.current_Files:
            file_button = ct.CTkButton(self, text=file, command=openCommand)
            file_button.pack(pady=5, padx=10, fill="x")



#-----------Windows
class root(ct.CTk):
    def __init__(self):
        super().__init__()
        self.title("Rocket Memoir Main Window")
        self.geometry('720x500')
        self.minsize(720, 500)
        self.attributes('-topmost', False)
        self.titleFocus = ct.CTkLabel(
            self, 
            text="ROCKET MEMOIR🚀",
            font=("Helvetica", 32,"bold")
            )
        self.titleFocus.grid(row=0, column=1, padx=10,pady=15, sticky="n")

        #Layout of Main Window
        self.grid_columnconfigure((0,2), weight=2)
        self.grid_columnconfigure(1, weight=0)
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=1)
        self.grid_rowconfigure(2, weight=0)

        #Files / User
        self.User=None
        self.publicFiles = ["example1.txt", "example2.txt"]
        self.userFiles = []


        #Frames/UI Setting/Initialization
        self.logFrame = None
        self.logWin = None
        self.fileFrame = None
        self.sessionWin = None
        self.accountWin = None
    #---- Main Functions
        print(self.User) 
        self.MainUiBuild()
        self.protocol('WM_DELETE_WINDOW', self.on_closing) 


    def on_closing(self):
        if self.User is not None:
            print("User Login Detected")
            print(self.User)
            self.User = None
            print(self.User)
            self.destroy()
        else:
            print("No User Login Detected")
            self.destroy()
       

    def open_LogWindow(self):
        if self.logWin is None or not self.logWin.winfo_exists():
            self.logWin = Login(self, pushback=self.usr_state)
            self.logWin.focus_set()
        else:
            self.logWin.focus()

    def open_SessionWindow(self):
        if self.sessionWin is None or not self.sessionWin.winfo_exists():
            self.sessionWin = Session(self, current_user=self.User, pushback=self.usr_state)
        else:
            self.sessionWin.focus_set()

    def open_AccountWindow(self):
        if self.accountWin is None or not self.accountWin.winfo_exists():
            self.accountWin = AccountWindow(self, pushback1=self.MainUiBuild, pushback2=self.open_SessionWindow, user=self.User, current_Files=self.currentFiles())
        else:
            self.accountWin.focus_set()
        
    def MainUiBuild(self):
        if self.logFrame is not None:
            self.logFrame.destroy()
        if self.fileFrame is not None:
            self.fileFrame.destroy()

        self.logFrame = login_frame(self, current_usr=self.User, loginCommand=self.open_LogWindow, logoutCommand=self.logout, openAccountCommand=self.open_AccountWindow)
        self.logFrame.grid(row=0, column=0, sticky="nw", padx=10, pady=10)

        self.fileFrame = MW_fileFrame(self, current_usr=self.User, current_Files=self.currentFiles(), openCommand=self.open_SessionWindow)
        self.fileFrame.grid(row=1, column=1, sticky="nw", padx=10, pady=10)


    def currentFiles(self):
        if self.User is not None:
            self.userFiles = [file[0] for file in accounts.cursor.execute("SELECT file_name FROM file_info WHERE file_owner = ?", (self.User,)).fetchall()]
            return self.userFiles, self.publicFiles 
        else:
            return self.publicFiles

    def usr_state(self, usr_name):
        self.User = usr_name
        self.MainUiBuild()
      
    def logout(self):
        self.User = None
        self.MainUiBuild()



#--Login Window
#All the Logic on the window that pops up when you attempt login
class Login(ct.CTkToplevel):
    def __init__(self, root, pushback):
        super().__init__()
        self.pushback = pushback
        
        #Entry Boxes
        self.geometry("275x300")
        self.bar=ct.CTkLabel(self, text="Testing Login")
        self.title("")
        self.minsize(275, 300)
        self.user_entry = ct.CTkEntry(self, placeholder_text="Username...", width=150, height=35)
        self.user_entry.pack(pady=10)
        self.pw_entry = ct.CTkEntry(self, placeholder_text="Password...", show="*", width=150, height=35)
        self.pw_entry.pack(pady=10)

        #LOG/REG/DELETE Button Display
        self.register_b = ct.CTkButton(self, text="Register", text_color="Black", fg_color="Orange", command=self.reg_FC)
        self.register_b.pack(pady=10)
        self.button_login = ct.CTkButton(self, text="Login", command=self.authentication)
        self.button_login.pack(pady=5)
        self.delete_b = ct.CTkButton(self, text = "Delete Account", fg_color="red", hover_color="orange",command=self.delete_acc)
        self.delete_b.pack(pady=5)

        self.curstate = ct.CTkLabel(self, text=" ")
        self.curstate.pack(pady=5)

    #attempt_login and reg_FC can be found in accounts.py. Didn't want to clutter this file  
    def reg_FC(self):
        user = self.user_entry.get().strip()
        pw = self.pw_entry.get().strip()
        login_process = accounts.reg_att(user,pw)
        if  login_process == 1:
            self.curstate.configure(text="Username already exists.", text_color="red")
        elif login_process == 0:
            self.curstate.configure(text="Sucess in creation!", text_color="green")
        else:
            self.curstate.configure(text="Alleged max accounts. Or some other issue...", text_color="yellow")

    def authentication(self):
        user = self.user_entry.get().strip()
        pw = self.pw_entry.get().strip()

        if accounts.attempt_login(user,pw):
            self.curstate.configure(text="Login Sucess!", text_color="green")
            self.pushback(user)
            self.after(850, self.destroy)
            
        else:
            self.curstate.configure(text="Uh no, something went wrong with logging in.\nTry again?", text_color="red")

    def This_Will_Be_Changed(self):
        user = self.user_entry.get().strip()
        pw = self.pw_entry.get().strip()
        results = accounts.del_lookup(user, pw)
        if results == 0:
            print("account sucessfully deleted")
        elif results == 2:
            print("Need to fix this!")
        else:
            print("Some error has occured")
        
    def delUser_login(self):
        self.This_Will_Be_Changed()
        self.pushback(None)
        self.destroy()


    def delete_acc(self):
        warning_window = ct.CTkToplevel(self, fg_color="Orange")
        warning_window.title("")
        warning_window.minsize(150,65)
        warning_window.focus()
        warning_window.grab_set()

        warning_window.warning_label = ct.CTkLabel(warning_window, 
                                                    text="ARE YOU SURE YOU WANT TO DELETE YOUR ACCOUNT?",
                                                    text_color="Black", 
                                                    font=("Helvetica", 15,"bold"),
                                                    border_width=2)
        warning_window.warning_label.pack(pady = 1)
        warning_window.confirm_button = ct.CTkButton(warning_window, text="Yes", text_color="White", fg_color="Black", hover_color="green", command=self.delUser_login)
        warning_window.confirm_button.pack(pady=3)
        warning_window.deny_button = ct.CTkButton(warning_window, text="No", text_color="White", fg_color="Black", hover_color="red", command=warning_window.destroy)
        warning_window.deny_button.pack(pady=3)
        warning_window.warning_label2 = ct.CTkLabel(warning_window, 
                                                            text="ASSOCIATED FILES WILL BE DELETED ALSO",
                                                            text_color="Black", 
                                                            font=("Helvetica", 15,"bold"),
                                                            border_width=2)
        warning_window.warning_label2.pack(pady = 1)
        
        
#-- Account Page Window
#Window where the user can view their personal files and scores
class AccountWindow(ct.CTkToplevel):
    def __init__(self, root, pushback1, pushback2, user, current_Files):
        super().__init__()
        self.title(f"{user}'s Account Page")
        self.minsize(350, 217)

        self.pushback1 = pushback1
        self.pushback2 = pushback2
        self.user = user
        self.current_Files = current_Files
        self.ACfileFrame = AC_fileFrame(self, current_usr=self.user, current_Files=current_Files, openCommand=self.pushback2)
        self.ACfileFrame.pack(pady=10, padx=10, fill="both")


        self.uploadButton = ct.CTkButton(self, text="Upload a File", command=self.uploadFile)
        self.deleteButton = ct.CTkButton(self, text="Delete a File", command=self.deleteFile)
        self.deleteAccountButton = ct.CTkButton(self, text="Delete Account", fg_color="red", hover_color="orange")
        self.uploadButton.pack(pady=5)
        self.deleteButton.pack(pady=5)
        self.deleteAccountButton.pack(pady=5)

    def uploadFile(self):
        filepath = ct.filedialog.askopenfilename(title="Select a file", 
                                     initialdir=files.folder_path, 
                                     filetypes=[("Text files", "*.txt")])

        if not filepath:
            return

        content = files.extrap_file_info(filepath)
        if content == 1:
            mb(title="File Size Error", message="File size exceeds 1000 bytes. Please select a smaller file.", icon="warning")
            return
        elif content == 2:
            mb(title="File Content Error", message="File content is too short (less than 60 characters). Please select a longer file.", icon="warning")
            return

        files.save_FileInfo(filepath, ct.basename(filepath), content, self.User)
        self.MainUiBuild()

    def deleteFile(self):
        file_name = ct.CTkInputDialog(title="Delete File", text="Enter the name of the file to delete:").get_input()
        if not file_name:
            return

        result = files.file_search(file_name, self.User)
        if result == 0:
            accounts.cursor.execute("DELETE FROM file_info WHERE file_name = ? AND file_owner = ?", (file_name, self.User))
            accounts.db.commit()
            mb(title="File Deleted", message=f"File '{file_name}' has been deleted.", icon="info")
            self.MainUiBuild()
        else:
            mb(title="File Not Found", message=f"No such file called '{file_name}' found under this user.", icon="error")

    def AC_MainUiBuild(self):
        if self.ACfileFrame is not None:
            self.ACfileFrame.destroy()

        self.ACfileFrame = AC_fileFrame(self, current_usr=self.user, current_Files=self.current_Files, openCommand=self.open_SessionWindow)
        self.ACfileFrame.pack(pady=10, padx=10, fill="both")


    


#-- Session Window
#Session window where a user will type
class Session(ct.CTkToplevel):
    def __init__(self, root, current_user, pushback):
        super().__init__()
        self.pushback = pushback
        self.current_user = current_user

        if self.current_user is not None:
            self.title(f"{current_user}'s Session Window")
        else:
            self.title("Session Window")
        self.minsize(350, 350)
        self.grab_set()

        self.typingBox= ct.CTkTextbox(self, width=300, height=200)
        self.score = ct.CTkLabel(self, text="Score: 0 WPM")
        self.FileTitle = ct.CTkLabel(self, text="")
        self.typingBox.pack(pady=10)
        self.score.pack(pady=10)
