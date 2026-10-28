import customtkinter as ct
import files, accounts, session
import random

Logged_in = 0
curr_Usr = "All"
ct.set_appearance_mode("System")
ct.set_default_color_theme("green")
color_list = ["#13cb19", "#7f0fa8", "#f29ef7", "#0baff9", "#851933", "#d6d0ea", "#ec1364"]

#-----------Base
class root(ct.CTk):
    def __init__(self):
        super().__init__()
        global curr_Usr
        self.title("RocketMemoir Main Window")
        self.geometry('720x500')
        self.minsize(720, 500)
        self.attributes('-topmost', False)
        self.titleFocus = ct.CTkLabel(
            self, 
            text="ROCKET MEMOIR🚀",
            font=("Helvetica", 32,"bold")
            )
        self.userDisplay = ct.CTkLabel(self, text=curr_Usr, 
                                       text_color="white",
                                       border_color="black",
                                       border_width=3)
        
        self.userDisplay.pack(pady = 5)
        self.titleFocus.pack(pady = 10)
        print(curr_Usr) 
        self.protocol('WM_DELETE_WINDOW', self.on_closing) 

        #----login button display
        self.logWin = None
        self.button_login = ct.CTkButton(self, text="Login/Register", command=self.open_LogWindow)
        self.button_login.pack(padx=20, pady=20)

        #----upload button+file display
        self.sessWin = None
        self.warninglabel = ct.CTkLabel(self, text="DEMO")
        self.warninglabel.pack(pady=5)
        self.file_grid = ct.CTkScrollableFrame(self)
        self.file_grid.pack(pady=20)
        self.upload_b = ct.CTkButton(self, text="Upload", fg_color="Yellow", hover_color="Orange", text_color="Black") 
        self.upload_b.pack(pady = 5)

        for i in range(len(files.default_sessfiles)):
            self.filebuttons=ct.CTkButton(
                self.file_grid, 
                fg_color=random.choice(color_list), 
                text=files.default_sessfiles[i], 
                text_color="Black").pack(pady=2)


    def on_closing(self):
        global curr_Usr
        global Logged_in
        print(curr_Usr)
        curr_Usr = "All"
        Logged_in = 0
        self.destroy()

        ##Frames?

    def open_LogWindow(self):
        if self.logWin is None or not self.logWin.winfo_exists():
            self.logWin = Login()
            self.logWin.focus_set()
        else:
            self.logWin.focus()

        
#----------- Login Window
#All the Logic on the window that pops up when you attempt login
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
            self.curstate.configure(text="allegedly, username exists.", text_color="red")
        elif login_process == 0:
            self.curstate.configure(text="alleged sucess in creation.", text_color="green")
        else:
            self.curstate.configure(text="alleged max accounts. Or some other issue.", text_color="yellow")

    def authentication(self):
        user = self.user_entry.get().strip()
        pw = self.pw_entry.get().strip()

        if accounts.attempt_login(user,pw):
            global Logged_in 
            Logged_in = 1
            global curr_Usr
            curr_Usr = user
            self.curstate.configure(text="Login Sucess!", text_color="green")
        else:
            self.curstate.configure(text="Uh no, something went wrong with logging in.\nTry again?", text_color="red")

    def delete_acc(self):
        warning_window = ct.CTkToplevel(self, fg_color="Red")
        warning_window.minsize(50,50)
        warning_window.focus()
        warning_window.grab_set()

        warning_window.warning_label = ct.CTkLabel(warning_window, 
                                                    text="ARE YOU SURE YOU WANT TO DELETE YOUR ACCOUNT?",
                                                    text_color="Black", 
                                                    font=("Helvetica", 22,"bold"),
                                                    border_width=2)
        warning_window.warning_label.pack(pady = 1)
        warning_window.confirm_button = ct.CTkButton(warning_window, text="Yes", hover_color="Green")
        warning_window.confirm_button.pack(pady=3)
        warning_window.deny_button = ct.CTkButton(warning_window, text="No",hover_color="red")
        warning_window.deny_button.pack(pady=3)

        


         


#----------- Session Window
#Session window where a user will type


#----------- Account Page Window
#Window where the user can view their personal files and scores 