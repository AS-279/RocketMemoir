import customtkinter as ct
import files, accounts

ct.set_appearance_mode("System")
ct.set_default_color_theme("green")


#-----------Base
class root(ct.CTk):
    def __init__(self):
        super().__init__()
        self.title("RocketMemoir Main Window")
        self.geometry('1000x700')

    
        self.button_login = ct.CTkButton(self, text="Login", command=self.open_toplevel)
        self.button_login.pack(padx=20, pady=20)

        self.toplevel_window = None

    def open_toplevel(self):
        if self.toplevel_window is None or not self.toplevel_window.winfo_exists():
            self.toplevel_window = Login(self)  # create window if its None or destroyed
        else:
            self.toplevel_window.focus()
        
#----------- Login Window
#The window that pops up when you attempt login
class Login(ct.CTkToplevel):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.geometry("300x200")
        self.label=ct.CTkLabel(self, text="Testing Login")
        self.title("")

        self.user_entry = ct.CTkEntry(self, placeholder_text="Username...", width=150, height=35)
        self.user_entry.pack(pady=10)
        self.pw_entry = ct.CTkEntry(self,placeholder_text="Password...", show="*", width=150, height=35)
        self.pw_entry.pack(pady=10)

        #attempt_login can be found in accounts.py. Didn't want to clutter this file
        self.button_login = ct.CTkButton(self, text="Login", command=self.authentication)
        self.button_login.pack(pady=10)

        self.state = ct.CTkLabel(self, text="")
        self.status.pack(pady=5)
        
    def authentication(self):
        user = self.user_entry.get().strip()
        pw = self.pw_entry.get().strip()
        if accounts.attempt_login(user,pw):
            self.label2=ct.CTkLabel(self, text="This worked!")
        else:
            self.state.configure(text="Uh no, something went wrong. Try again?", text_color="red")






#----------- Session Window
#Session window where a user will type



#----------- Account Page Window
#Window where the user can view their personal files and scores 