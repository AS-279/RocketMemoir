from pathlib import Path
import customtkinter as ct
import files, accounts
import time
from CTkMessagebox import CTkMessagebox as mb 

ct.set_appearance_mode("System")
ct.set_default_color_theme("green")
color_list = ["#13cb19", "#7f0fa8", "#f29ef7", "#0baff9", "#851933", "#d6d0ea", "#ec1364"]

#----Repetitive Design Elemenmts. L/D depedning on system theme.
RADIUS       = 10
SURFACE      = ("gray92", "gray17") 
ROW_BG       = ("gray86", "gray23")  
ROW_HOVER    = ("gray78", "gray29")
TEXT         = ("gray10", "gray92")
#For unavailable options
MUTED        = ("gray40", "gray65")
BORDER       = ("gray70", "gray32")
DANGER       = "#D9534F"
DANGER_HOVER = "#C9302C"
SUCCESS_TXT  = ("#2e7d32", "#5fd068")
ERROR_TXT    = ("#c62828", "#ff6b6b")
WARN_TXT     = ("#b26a00", "#ffb74d")

# Reusable button styles (primary = the theme's green default)
SECONDARY_BTN = dict(fg_color=ROW_BG, hover_color=ROW_HOVER, text_color=TEXT)
OUTLINE_BTN   = dict(fg_color="transparent", hover_color=ROW_BG, text_color=TEXT,
                     border_width=1, border_color=BORDER)
DANGER_BTN    = dict(fg_color=DANGER, hover_color=DANGER_HOVER, text_color="white")

#standarize fonts bc I hate inputting them]
def font(size=14, weight="normal"):
    return ct.CTkFont(size=size, weight=weight)


#----Frames
class login_frame(ct.CTkFrame):
    def __init__(self, root, current_usr, loginCommand, logoutCommand, openAccountCommand):
        super().__init__(root, fg_color="transparent")
        self.loginCommand = loginCommand
        self.logoutCommand = logoutCommand
        self.openAccountCommand = openAccountCommand

        self.userLabel = ct.CTkLabel(self, text="Hello Guest!", text_color=MUTED, font=font(13))
        self.AccountButton = ct.CTkButton(self, width=90, height=30, corner_radius=RADIUS, command=self.openAccountCommand, **SECONDARY_BTN)
        self.loginButton = ct.CTkButton(self, width=80, height=30,text="Login", command=self.loginCommand)
        self.logoutButton = ct.CTkButton(self, width=80, height=30, corner_radius=RADIUS, text="Logout", command=self.logoutCommand, **DANGER_BTN)
        self.refresh_user(current_usr)

    def refresh_user(self, current_usr):
        for widget in (self.loginButton, self.logoutButton, self.userLabel, self.AccountButton):
            widget.pack_forget()

        if current_usr is None:
            self.loginButton.pack(side="left")
            self.userLabel.pack(side="left", padx=10)
        else:
            self.AccountButton.configure(text=f"{current_usr}")
            self.AccountButton.pack(side="left")
            self.logoutButton.pack(side="left", padx=8)
              

class MW_fileFrame(ct.CTkScrollableFrame):
    def __init__(self, root, current_usr, openCommand):
        super().__init__(root, width=340, corner_radius=RADIUS + 2, fg_color=SURFACE,
                         label_text="Available Files", label_anchor="n",
                         label_font=font(15, "bold"))
        self.openCommand = openCommand
        self.current_usr = current_usr  

        self.refresh_files(root.current_Files)

    def refresh_files(self, current_files):
        for widget in self.winfo_children():
            widget.destroy()
        self.current_Files = current_files
        if not self.current_Files:
            ct.CTkLabel(self, text="No files yet.\nLog in to upload your own.",
                        text_color=MUTED, justify="center").pack(pady=30)
            return

        for file_name, wpm, error_rate in self.current_Files:
            row = ct.CTkFrame(self, fg_color=ROW_BG, corner_radius=RADIUS)
            row.pack(fill="x", pady=4, padx=4)
            row.grid_columnconfigure(0, weight=1)

            file_button = ct.CTkButton(
                row, text=file_name, height=38, corner_radius=RADIUS,
                command=lambda f=file_name: self.openCommand(f),
                **SECONDARY_BTN,
            )
            file_button.grid(row=0, column=0, padx=(8, 6), pady=8, sticky="ew")

            if wpm is None or error_rate is None:
                score_text = "N/A"
            else:
                score_text = f"{wpm:.1f} WPM | {error_rate:.1f}% errors"
            ct.CTkLabel(row, text=score_text, text_color=MUTED, font=font(13)
                        ).grid(row=0, column=1, padx=(6, 8))


class AC_fileFrame(ct.CTkScrollableFrame):
    SCORE_WIDTH = 190
    LOCK_WIDTH = 44

    def __init__(self, root, current_usr, openCommand, toggleCommand):
        super().__init__(root, corner_radius=RADIUS + 2, fg_color=SURFACE,
                         label_text=f"{current_usr}'s Score and Files", label_anchor="n",
                         label_font=font(15, "bold"))
        self.openCommand = openCommand
        self.toggleCommand = toggleCommand
        self.current_usr = current_usr  
        self.refresh_files(root.current_Files)

    def refresh_files(self, current_files):
        self.current_Files = current_files
        for widget in self.winfo_children():
            widget.destroy()

        if not self.current_Files:
            ct.CTkLabel(self, text="No files yet. Use “Upload a File” to add one.",
                        text_color=MUTED).pack(pady=30)
            return

        for file_name, wpm, ErrorRate, is_locked, file_owner in self.current_Files:
            row = ct.CTkFrame(self, fg_color=ROW_BG, corner_radius=RADIUS)
            row.pack(fill="x", pady=4, padx=4)
            row.grid_columnconfigure(0, weight=1)
            row.grid_columnconfigure(1, minsize=self.SCORE_WIDTH)
            row.grid_columnconfigure(2, minsize=self.LOCK_WIDTH + 10)

            file_button = ct.CTkButton(
                row, text=file_name, height=34,
                command=lambda f=file_name: self.openCommand(f),
            )
            file_button.grid(row=0, column=0, padx=(8, 6), pady=8, sticky="ew")

            if wpm is None:
                score_text = "N/A"
            else:
                score_text = f"{wpm:.1f} WPM | {ErrorRate:.1f}% errors"

            ct.CTkLabel(row, text=score_text, text_color=MUTED, font=font(13)
                        ).grid(row=0, column=1, padx=6)

            if file_owner == self.current_usr:
                lock_button = ct.CTkButton(
                    row,
                    text="🔓" if is_locked else "🔐",
                    width=self.LOCK_WIDTH, height=34, corner_radius=RADIUS - 2,
                    font=("Arial", 18),
                    command=lambda name=file_name, locked=not bool(is_locked): self.toggleCommand(name, locked),
                    **OUTLINE_BTN,
                )
                lock_button.grid(row=0, column=2, padx=(0, 8), pady=8)


class MainFrame(ct.CTkFrame):
    def __init__(self, root):
        super().__init__(root, fg_color="transparent")
        #Layout
        self.root = root 
        self.current_Files = root.currentFiles()
        self.grid_columnconfigure((0, 2), weight=1, uniform="side")
        self.grid_columnconfigure(1, weight=0)
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=1)
       
        root.title("Rocket Memoir")
        self.logFrame = None
        self.fileFrame = None


        # Title block
        titleBlock = ct.CTkFrame(self, fg_color="transparent")
        titleBlock.grid(row=0, column=1, padx=10, pady=(10, 14), sticky="n")
        self.titleFocus = ct.CTkLabel(
                    titleBlock, 
                    text="ROCKET MEMOIR🚀",
                    font=("Helvetica", 32, "bold")
                    )
        self.titleFocus.pack()
        ct.CTkLabel(titleBlock, text="Pick a file to start a typing session, or log in to upload your own!",
                    text_color=MUTED, font=font(13)).pack(pady=(2, 0))

        self.logFrame = login_frame(self, current_usr=root.User, loginCommand=root.open_LogWindow, logoutCommand=root.logout, openAccountCommand=root.open_AccountWindow)
        self.logFrame.grid(row=0, column=0, sticky="nw", padx=10, pady=10)
        
        self.fileFrame = MW_fileFrame(self, current_usr=root.User, openCommand=root.Load_SessionFrame)
        self.fileFrame.grid(row=1, column=1, sticky="ns", padx=10, pady=(0, 10))

    def refresh_data(self):
        self.current_Files = self.root.currentFiles()
        self.fileFrame.refresh_files(self.current_Files)
        self.logFrame.refresh_user(self.root.User)

    
#-----------Windows
#--Main Window //"Host Window"
class root(ct.CTk):
    def __init__(self):
        super().__init__()
        self.title("Rocket Memoir")
        self.geometry('1280×720')
        self.minsize(720, 500)
        self.attributes('-topmost', False)
        
        #Files / User
        self.User=None
        self.publicFiles = []
        self.userFiles = []
        #Frames/UI Setting/Initialization
        self.logWin = None
        self.accountWin = None
        self.current_scene = None
        self.publicFiles = files.PublicFiles()
        self.loadedContent = []
        self.loadedFile = None
    #---- Main Functions
        print(self.User)
        self.switch(MainFrame) 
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
    
    def switch(self, Frame):
        if self.current_scene is not None:
            self.current_scene.destroy()
        self.current_scene = Frame(self)
        self.current_scene.pack(fill="both", expand=True, padx=14, pady=14)

    def open_LogWindow(self):
        if self.logWin is None or not self.logWin.winfo_exists():
            self.logWin = Login(self, pushback=self.usr_state)
            self.logWin.focus_set()
        else:
            self.logWin.focus()

    def open_AccountWindow(self):
        if self.accountWin is None or not self.accountWin.winfo_exists():
            self.accountWin = AccountWindow(self, pushback1=self.Load_SessionFrame, pushback2=self.logout, user=self.User)
        else:
            self.accountWin.focus_set()

    def Load_SessionFrame(self, file):
        #currently not used since locked files aren't displayed to other users at all
        if not accounts.IF_CanAccessfile(self.User, file):
            mb(title="Access Denied", message="You do not have access to this file.", icon="error")
            return

        content = accounts.cursor.execute("SELECT file_content FROM file_info WHERE file_name = ?", (file,)).fetchone()[0]
        self.loadedContent = content
        self.loadedFile = file
        for windows in self.winfo_children():
            if isinstance(windows, ct.CTkToplevel):
                windows.destroy()
        self.switch(Session)
        
    def refreshMF(self):
        if isinstance(self.current_scene, MainFrame):
            self.current_scene.refresh_data()
        
    def currentFiles(self):
        return accounts.getAccessibleFileScores(self.User)

    def usr_state(self, usr_name):
        self.User = usr_name
        self.refreshMF()
      
    def logout(self):
        self.User = None
        if self.accountWin is not None and self.accountWin.winfo_exists():
            self.accountWin.destroy()
        self.refreshMF()


#--Login Window
#All the Logic on the window that pops up when you attempt login
class Login(ct.CTkToplevel):
    def __init__(self, root, pushback):
        super().__init__()
        self.pushback = pushback
        
        self.title("Login")
        self.geometry("300x400")
        self.minsize(300, 360)

        #Topbar
        self.bar = ct.CTkLabel(self, text="Welcome", font=font(22, "bold"))
        self.bar.pack(pady=(28, 2))
        ct.CTkLabel(self, text="Log in or create an account", text_color=MUTED,
                    font=font(13)).pack(pady=(0, 18))

        #Entry Boxes
        self.user_entry = ct.CTkEntry(self, placeholder_text="Username...", width=220, height=38, corner_radius=RADIUS)
        self.user_entry.pack(pady=6)
        self.pw_entry = ct.CTkEntry(self, placeholder_text="Password...", show="*", width=220, height=38, corner_radius=RADIUS)
        self.pw_entry.pack(pady=6)

        #LOG/REG Button Display
        self.button_login = ct.CTkButton(self, text="Login", width=220, height=38, corner_radius=RADIUS, command=self.authentication)
        self.button_login.pack(pady=(16, 6))
        self.register_b = ct.CTkButton(self, text="Register", width=220, height=38, corner_radius=RADIUS,
                                       command=self.reg_FC, **OUTLINE_BTN)
        self.register_b.pack(pady=6)

        self.curstate = ct.CTkLabel(self, text=" ", wraplength=250, justify="center", font=font(13))
        self.curstate.pack(pady=8)

        # Enter key submits the login
        self.bind("<Return>", lambda event: self.authentication())
        self.after(100, self.user_entry.focus_set)

    #attempt_login and reg_FC can be found in accounts.py. Didn't want to clutter this file  
    def reg_FC(self):
        user = self.user_entry.get().strip()
        pw = self.pw_entry.get().strip()
        login_process = accounts.reg_att(user,pw)
        if  login_process == 1:
            self.curstate.configure(text="Username already exists.", text_color=ERROR_TXT)
        elif login_process == 0:
            self.curstate.configure(text="Success in creation!", text_color=SUCCESS_TXT)
        else:
            self.curstate.configure(text="Alleged max accounts. Or some other issue...", text_color=WARN_TXT)

    def authentication(self):
        user = self.user_entry.get().strip()
        pw = self.pw_entry.get().strip()

        if accounts.attempt_login(user,pw):
            self.curstate.configure(text="Login Success!", text_color=SUCCESS_TXT)
            self.pushback(user)
            self.after(550, self.destroy)
            
        else:
            self.curstate.configure(text="Uh no, something went wrong with logging in.\nTry again?", text_color=ERROR_TXT)

        
#-- Account Page Window
#Window where the user can view their personal files and scores
class AccountWindow(ct.CTkToplevel):
    def __init__(self, root, pushback1, pushback2, user):
        super().__init__(root)
        self.title(f"{user}'s Account Page")
        self.geometry("800×600")
        self.minsize(560, 380)
        self.Oroot = root
        self.pushback1 = pushback1
        self.pushback2 = pushback2
        self.User = user
        self.current_Files = accounts.getFileScores(self.User)

        self.MFF = root.refreshMF
        self.ACfileFrame = None
        self.buttonBar = None
        self.uploadButton = None
        self.deleteButton = None
        self.deleteAccountButton = None
        self.AC_MainUiBuild()


    def uploadFile(self):
        filepath = ct.filedialog.askopenfilename(title="Select a file", 
                                     initialdir=files.folder_path, 
                                     filetypes=[("Text files", "*.txt")])

        if not filepath:
            return

        name = Path(filepath).stem
        if files.Check_Exists(name):
            mb(title="Existential Crisis", message="A file with this name has already been uploaded. Please choose another file, or rename this file.", icon="warning")
            return

        content = files.extrap_file_info(filepath)
        if content == 1:
            mb(title="File Size Error", message=f"File size exceeds the {files.FILE_SIZELIMIT} byte limit. Please select a smaller file.", icon="warning")
            return
        elif content == 2:
            mb(title="File Content Error", message=f"File content is too short (less than {files.FILE_CONTENTLIMIT} characters). Please select a longer file.", icon="warning")
            return


        accounts.save_FileInfo(filepath, name, content, self.User)
        

        
        self.refresh_data()

    def deleteFile(self):
        file_name = ct.CTkInputDialog(title="Delete File", text="Enter the name of the file to delete:").get_input()
        if not file_name:
            return

        result = files.file_search(file_name, self.User)
        if result == 0:
            accounts.cursor.execute(
                "DELETE FROM user_file_scores WHERE file_name = ?",
                (file_name,),
            )
            accounts.cursor.execute("DELETE FROM file_info WHERE file_name = ? AND file_owner = ?", (file_name, self.User))
            accounts.db.commit()
            mb(title="File Deleted", message=f"File '{file_name}' has been deleted.", icon="info")
            self.refresh_data()
        elif result == 1:
            mb(title="!", message=f"File '{file_name}' cannot be deleted because you do not own this file.", icon="error")
        else:
            mb(title="File Not Found", message=f"No such file called '{file_name}' found under this user.", icon="error")

    def AC_MainUiBuild(self):
        if self.ACfileFrame is not None:
            self.ACfileFrame.destroy()
        if self.buttonBar is not None:
            self.buttonBar.destroy() 

        self.buttonBar = ct.CTkFrame(self, fg_color="transparent")
        self.buttonBar.pack(side="bottom", fill="x", padx=14, pady=(0, 14))

        self.uploadButton = ct.CTkButton(self.buttonBar, text="Upload a File", height=36,
                                         corner_radius=RADIUS, command=self.uploadFile)
        self.deleteButton = ct.CTkButton(self.buttonBar, text="Delete a File", height=36,
                                         corner_radius=RADIUS, command=self.deleteFile, **OUTLINE_BTN)
        self.deleteAccountButton = ct.CTkButton(self.buttonBar, text="Delete Account", height=36,
                                                corner_radius=RADIUS, command=self.DeleteAccount, **DANGER_BTN)
        self.uploadButton.pack(side="left", padx=(0, 8))
        self.deleteButton.pack(side="left")
        self.deleteAccountButton.pack(side="right")

        self.ACfileFrame = AC_fileFrame(
            self,
            current_usr=self.User,
            openCommand=self.pushback1,
            toggleCommand=self.toggle_file_lock,
        )
        self.ACfileFrame.pack(pady=14, padx=14, fill="both", expand=True)

    def refresh_data(self):
        self.MFF()
        self.current_Files = accounts.getFileScores(self.User)
        self.ACfileFrame.refresh_files(self.current_Files)

    def toggle_file_lock(self, file_name, locked):
        if not accounts.LockFile(file_name, self.User, locked):
            mb(
                title="Access Update Failed",
                message="Only the owner can change access to this file.",
                icon="error",
            )
            return
        self.refresh_data()

    def DeleteAccount(self):
        warning_message = mb(master=self, title="Delete Account", 
           message="Are you sure you want to delete your account? This action cannot be undone. All associated files will also be deleted.", 
           icon="warning", option_1="No", option_2="Yes")

        warning_message.grab_set()
        Usr_C = warning_message.get()

        if Usr_C == "Yes":
            accounts.delUser(self.User)
            self.pushback2()


#-- Session Frame
class Session(ct.CTkFrame):
    #for presentation. Default 60
    SESSION_SECONDS = 60
    def __init__(self, root):
        super().__init__(root, fg_color="transparent")
        self.root = root
        self.chosenFile = root.loadedContent
        self.Passage = files.pickRandomExerpt(self.chosenFile, files.FILE_CONTENTLIMIT)
        self.startTime = None
        self.timerTicks = None
        self.countdownState = None
        self.countdown_remaining = 3
        self.finished = False
        self.backspaces = 0
       

        #Title middle, EXIT left, User on the right.
        header = ct.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=20, pady=(6, 0))
        ct.CTkButton(header, text="Exit", width=90, height=32, corner_radius=RADIUS,
                     command=self.exit_session, **OUTLINE_BTN).pack(side="left")
        
        self.user_label = root.User if root.User is not None else "Guest"
        ct.CTkLabel(header, text=f"Logged in as {self.user_label}", text_color=MUTED,
                    font=font(13)).pack(side="right")

        #Random exerpt being read // typed.
        passageCard = ct.CTkFrame(self, corner_radius=RADIUS + 2, fg_color=SURFACE)
        passageCard.pack(fill="x", padx=20, pady=(16, 10))
        ct.CTkLabel(passageCard, text=self.Passage, wraplength=600, justify="left",
                    font=font(18)).pack(padx=18, pady=16)

        self.box = ct.CTkTextbox(
            self, height=140, font=font(18), state="disabled",
            corner_radius=RADIUS, border_width=1, border_color=BORDER, wrap="word")
        self.box.pack(fill="x", padx=20, pady=10)

        self.box.bind("<BackSpace>", self.backspaceEvent)
        # Timer + progress bar
        self.timer = ct.CTkLabel(self, text="Press Start when you're ready.", font=font(16, "bold"))
        self.timer.pack(pady=(8, 4))
        self.progress = ct.CTkProgressBar(self, height=8, corner_radius=4)
        self.progress.set(1)
        self.progress.pack(fill="x", padx=20, pady=(0, 6))

        self.result = ct.CTkLabel(self, text="", font=font(15), text_color=MUTED)
        self.result.pack(pady=5)
        self.startButton = ct.CTkButton(self, text="Start", width=160, height=40,
                                        corner_radius=RADIUS, font=font(15, "bold"),
                                        command=self.start_countdown)
        self.startButton.pack(pady=10)

    #count backspaces unless session was already finished or hasnt even started yet 
    def backspaceEvent(self, event):
        if self.startTime is None or self.finished:
            return
        if self.box.get("1.0", "end-1c"):
            self.backspaces += 1

    def start_countdown(self):
        self.startButton.configure(text="Start", state="disabled")
        self.timer.configure(text=f"Starting in {self.countdown_remaining}...")
        self.countdownState = self.after(1000, self.countdown_tick)

    def countdown_tick(self):
        self.countdownState = None
        self.countdown_remaining -= 1
        if self.countdown_remaining > 0:
            self.timer.configure(text=f"Starting in {self.countdown_remaining}...")
            self.countdownState = self.after(1000, self.countdown_tick)
            return

        self.timer.configure(text="Go!")
        self.box.configure(state="normal")
        self.box.focus_set()
        self.startTime = time.perf_counter()
        self.tick()

    #needed to update the timer adequately
    def tick(self):
        self.timerTicks = None
        if self.startTime is None or self.finished:
            return

        elapsed = time.perf_counter() - self.startTime
        remaining = self.SESSION_SECONDS - elapsed
        if remaining <= 0:
            self.finish_session(elapsed)
            return

        self.timer.configure(text=f"{remaining:.1f}s remaining")
        self.progress.set(remaining / self.SESSION_SECONDS)
        self.timerTicks = self.after(100, self.tick)



    def finish_session(self, elapsed):
        self.finished = True
        self.timerTicks = None
        self.box.configure(state="disabled")
        self.progress.set(0)

        typed_text = self.box.get("1.0", "end-1c")
        typed_chars = len(typed_text)
        expected_text = self.Passage[:typed_chars]
        #zip iterates over each element (letter) in typedtext and expected text, comparing them together to check whether they are the same.
        errors = sum(typed_char != expected_char for typed_char, expected_char in zip(typed_text, expected_text))

        errors += max(0, typed_chars - len(self.Passage))
        errors += self.backspaces

        elapsed_minutes = min(elapsed, self.SESSION_SECONDS) / 60
        
        if elapsed_minutes:
            wpm = typed_chars / 5 / elapsed_minutes   
        else:
            wpm = 0
        ErrorRate = errors / typed_chars * 100 if typed_chars else 0
        ErrorRate = min(ErrorRate, 100)  # Capped error rate so no 444% errors.

        self.timer.configure(text="Time's up!")
        self.result.configure(text=f"Result: {wpm:.1f} WPM | Error rate: {ErrorRate:.1f}%", text_color=TEXT)
        self.startButton.configure(
            text="Retry",
            command=self.retry_session,
            state="normal",
        )

        if self.root.User is not None:
            result = accounts.saveScores(
                self.root.User,
                self.root.loadedFile,
                wpm,
                ErrorRate,
            )
            if result == 1:
                self.result.configure(text=f"Result: Score was not higher than the existing score. Score not saved. | {wpm:.1f} WPM | Error rate: {ErrorRate:.1f}%")
            elif result == 0:
                self.result.configure(text=f"Result: {wpm:.1f} WPM | Error rate: {ErrorRate:.1f}% | Saved")
            else:
                mb( title="Score Not Saved", message="Some error occurred while saving the score.", icon="error",)

    def retry_session(self):
        self.finished = False
        self.startTime = None
        self.timerTicks = None
        self.countdownState = None
        self.countdown_remaining = 3
        self.backspaces = 0

        self.box.configure(state="normal")
        self.box.delete("1.0", "end")
        self.box.configure(state="disabled")
        self.progress.set(1)
        self.result.configure(text="", text_color=MUTED)
        self.timer.configure(text="Press Start when you're ready.")
        self.startButton.configure(
            text="Start",
            command=self.start_countdown,
            state="normal",
        )
        self.start_countdown()

    def exit_session(self):
        if self.countdownState is not None:
            self.after_cancel(self.countdownState)
        if self.timerTicks is not None:
            self.after_cancel(self.timerTicks)
        self.root.switch(MainFrame)
