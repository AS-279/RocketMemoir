import customtkinter as ctk

# 1. The Login Pop-up Window
class LoginPopup(ctk.CTkToplevel):
    def __init__(self, master, on_login_success):
        super().__init__(master)
        self.geometry("300x200")
        self.title("Login")
        self.on_login_success = on_login_success
        self.grab_set()

        self.username_entry = ctk.CTkEntry(self, placeholder_text="Enter username")
        self.username_entry.pack(pady=(35, 15), padx=20)

        self.login_btn = ctk.CTkButton(self, text="Log In", command=self.submit_login)
        self.login_btn.pack(pady=10)

    def submit_login(self):
        username = self.username_entry.get().strip()
        if username:
            # Pass the username back to MainApp
            self.on_login_success(username)
            self.destroy()


# 2. The Frame Class (Holds the text and button to update)
class TopLeftFrame(ctk.CTkFrame):
    def __init__(self, master, open_login_command):
        super().__init__(master)

        self.status_label = ctk.CTkLabel(self, text="Guest")
        self.status_label.pack(side="left", padx=(10, 15), pady=10)

        self.auth_btn = ctk.CTkButton(
            self, 
            text="Login", 
            width=80,
            command=open_login_command
        )
        self.auth_btn.pack(side="left", padx=(0, 10), pady=10)

    # Public method that MainApp can call to change text inside this frame
    def set_logged_in_state(self, username):
        self.status_label.configure(text=f"Welcome, {username}")
        self.auth_btn.configure(text="Logout")


# 3. The Main Window (Connects the Pop-up and the Frame)
class MainApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.geometry("450x300")
        self.title("Main Application")

        self.popup_window = None

        # Create the frame and save a reference to it (self.top_frame)
        self.top_frame = TopLeftFrame(self, open_login_command=self.open_login_popup)
        self.top_frame.grid(row=0, column=0, sticky="nw", padx=10, pady=10)

    def open_login_popup(self):
        if self.popup_window is None or not self.popup_window.winfo_exists():
            # Pass self.handle_login as the callback
            self.popup_window = LoginPopup(self, on_login_success=self.handle_login)
            self.popup_window.focus()
        else:
            self.popup_window.focus()

    def handle_login(self, username):
        # Tell the frame instance to update its own widgets
        self.top_frame.set_logged_in_state(username)


if __name__ == "__main__":
    app = MainApp()
    app.mainloop()
