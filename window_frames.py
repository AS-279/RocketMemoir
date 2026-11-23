import customtkinter as ct
import files, accounts, session
import random


ct.set_appearance_mode("System")
ct.set_default_color_theme("green")
color_list = ["#13cb19", "#7f0fa8", "#f29ef7", "#0baff9", "#851933", "#d6d0ea", "#ec1364"]


class login_frame(ct.CTkFrame):
    def __init__(self, root, current_usr, loginCommand, logoutCommand):
        super().__init__(root, fg_color=None)
        self.loginCommand = loginCommand
        self.logoutCommand = logoutCommand

        if current_usr is None:
            #aka If no user is logged in, display--
            self.loginButton = ct.CTkButton(self, width=20, height=20, bg_color="transparent", text="Login", command=self.loginCommand)
            self.loginButton.pack(side="left")
            self.userLabel = ct.CTkLabel(self, text="Hello Guest!")
            self.userLabel.pack(side="left", padx=10)
        else:
            ##aka if a user is currently logged in, display--
            self.userLabel = ct.CTkLabel(self, text=f"Hello {current_usr}!")
            self.userLabel.pack(side="left", padx=10)
            self.loginButton = ct.CTkButton(self, width=20,
                                             height=20, 
                                             fg_color="#D9534F", 
                                             hover_color="#C9302C", 
                                             text="Logout", 
                                             command=self.logoutCommand)
            self.loginButton.pack(side="left")

                    
    

#-----------Base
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

        #Files,
        self.User=None
        self.publicFiles = ["example1.txt", "example2.txt"]


        #Frames/UI Setting
        self.logFrame = None
        self.logWin = None
        self.fileFrame = None
        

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

    def MainUiBuild(self):
        if self.logFrame is not None:
            self.logFrame.destroy()
        if self.fileFrame is not None:
            self.fileFrame.destroy()

        self.logFrame = login_frame(self, current_usr=self.User, loginCommand=self.open_LogWindow, logoutCommand=self.logout)
        self.logFrame.grid(row=0, column=0, sticky="nw", padx=10, pady=10)
        




    def usr_state(self, usr_name):
        self.User = usr_name
        self.MainUiBuild()
      
    def logout(self):
        self.User = None
        self.MainUiBuild()


        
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
        
        
#----------- Account Page Window
#Window where the user can view their personal files and scores
class Account_Window(ct.CTkToplevel):
    def __init__(self, root, pushback, user):
        super().__init__()
        self.pushback = pushback
        self.title(f"{user}'s Account Page")
        self.minsize(100, 200)

    
#----------- Session Window
#Session window where a user will type


