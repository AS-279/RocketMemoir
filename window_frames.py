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
        self.title("Rocket Memoir Main Window")
        self.geometry('720x500')
        self.minsize(720, 500)
        self.attributes('-topmost', False)
        self.titleFocus = ct.CTkLabel(
            self, 
            text="ROCKET MEMOIR🚀",
            font=("Helvetica", 32,"bold")
            )
        self.userDisplay = ct.CTkLabel(self, text=f"Hello {curr_Usr}!",
                                       font=("Helvetica", 18,"bold"), 
                                       text_color="white",
                                       border_color="black",
                                       border_width=1)
        
        self.userDisplay.pack(pady = 5)
        self.titleFocus.pack(pady = 10)
        print(curr_Usr) 
        self.protocol('WM_DELETE_WINDOW', self.on_closing) 

        #----login button display
        self.logWin = None
        if Logged_in != 1:
            self.button_login = ct.CTkButton(self, text="Login/Register", command=self.open_LogWindow)
            self.button_login.pack(padx=20, pady=20)
        else:
            self.button_logout = ct.CTkButton(self, text="Logout", command=self.logout)
            self.button_logout.pack(padx=20, pady=20)

        #----upload button+file display
        self.sessWin = None
        self.warninglabel = ct.CTkLabel(self, text=" Login DEMO")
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

    def open_LogWindow(self):
        if self.logWin is None or not self.logWin.winfo_exists():
            self.logWin = Login(self, pushback=self.update_usr)
            self.logWin.focus_set()
        else:
            self.logWin.focus()

    def update_usr(self, new_user):
        self.userDisplay.configure(text=f"Hello {new_user}!")
        self.update
    

        
#----------- Login Window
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
            global Logged_in 
            Logged_in = 1
            global curr_Usr
            curr_Usr = user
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
        
    def destroy_login(self):
        global curr_Usr
        self.This_Will_Be_Changed()
        curr_Usr = "All"
        self.pushback(curr_Usr)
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
        warning_window.confirm_button = ct.CTkButton(warning_window, text="Yes", text_color="White", fg_color="Black", hover_color="green", command=self.destroy_login)
        warning_window.confirm_button.pack(pady=3)
        warning_window.deny_button = ct.CTkButton(warning_window, text="No", text_color="White", fg_color="Black", hover_color="red", command=warning_window.destroy)
        warning_window.deny_button.pack(pady=3)
        warning_window.warning_label2 = ct.CTkLabel(warning_window, 
                                                            text="ASSOCIATED FILES WILL BE DELETED ALSO",
                                                            text_color="Black", 
                                                            font=("Helvetica", 15,"bold"),
                                                            border_width=2)
        warning_window.warning_label2.pack(pady = 1)
        
        
#----------- Account Page Window
#Window where the user can view their personal files and scores
class Account_Window(ct.CTkToplevel):
    def __init__(self, root, pushback):
        super().__init__()
        global curr_Usr
        self.pushback = pushback
        self.title(f"Account Page of {curr_Usr}")
        self.minsize(100, 200)

    
#----------- Session Window
#Session window where a user will type


