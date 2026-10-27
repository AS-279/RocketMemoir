import customtkinter as ct
import files, accounts, session
import random


ct.set_appearance_mode("System")
ct.set_default_color_theme("green")
color_list = ["#13cb19", "#7f0fa8", "#f29ef7", "#0baff9", "#851933", "#d6d0ea", "#ec1364"]

#-----------Base
class root(ct.CTk):
    def __init__(self):
        super().__init__()
        self.title("RocketMemoir Main Window")
        self.geometry('720x500')
        self.minsize(720, 500)
        self.attributes('-topmost', False)
        self.titleFocus = ct.CTkLabel(
            self, 
            text="ROCKET MEMOIR🚀",
            font=("Helvetica", 32,"bold")
            )
        self.titleFocus.pack(pady = 10)


        self.logWin = None
        self.button_login = ct.CTkButton(self, text="Login/Register", command=self.open_LogWindow)
        self.button_login.pack(padx=20, pady=20)
        
        self.sessWin = None
        self.file_grid = ct.CTkScrollableFrame(self)
        self.file_grid.pack(pady=20)

        for i in range(len(files.obj_files)-1):
            self.filebuttons=ct.CTkButton(self.file_grid, fg_color=random.choice(color_list), text=files.obj_files[i]).pack(pady=10)

    def open_LogWindow(self):
        if self.logWin is None or not self.logWin.winfo_exists():
            self.logWin = Login()
            self.logWin.focus_set()
        else:
            self.logWin.focus()

        
#----------- Login Window
#The window that pops up when you attempt login
class Login(ct.CTkToplevel):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.geometry("275x300")
        self.bar=ct.CTkLabel(self, text="Testing Login")
        self.title("")
        self.minsize(275, 300)
        self.user_entry = ct.CTkEntry(self, placeholder_text="Username...", width=150, height=35)
        self.user_entry.pack(pady=10)
        self.pw_entry = ct.CTkEntry(self, placeholder_text="Password...", show="*", width=150, height=35)
        self.pw_entry.pack(pady=10)

        self.register_b = ct.CTkButton(self, text="Register", fg_color="Orange", command=self.reg_FC)
        self.register_b.pack(pady=10)

        self.button_login = ct.CTkButton(self, text="Login", command=self.authentication)
        self.button_login.pack(pady=5)
        self.delete_b = ct.CTkButton(self, text = "Delete Account (cosmetic for now)", fg_color="red", hover_color="orange")
        self.delete_b.pack(pady=5)

        self.curstate = ct.CTkLabel(self, text=" ")
        self.curstate.pack(pady=5)


    #attempt_login and reg_FC can be found in accounts.py. Didn't want to clutter this file  
    def reg_FC(self):
        user = self.user_entry.get().strip()
        pw = self.pw_entry.get().strip()
        login_process = accounts.reg_att(user,pw)
        if  login_process == 1:
            self.curstate.configure(text="honest to god yoloing rn, allegedly, username exists.", text_color="red")
        elif login_process == 0:
            self.curstate.configure(text="honest to god yoloing rn, alleged sucess.", text_color="green")
        else:
            self.curstate.configure(text="honest to god yoloing rn, alleged max accounts", text_color="yellow")

    def authentication(self):
        user = self.user_entry.get().strip()
        pw = self.pw_entry.get().strip()
        if accounts.attempt_login(user,pw):
            self.curstate.configure(text="Sucess!", text_color="green")
        else:
            self.curstate.configure(text="Uh no, something went wrong with logging in.\nTry again?", text_color="red")


#----------- Scrollable File Frame Grid


#----------- Session Window
#Session window where a user will type


#----------- Account Page Window
#Window where the user can view their personal files and scores 