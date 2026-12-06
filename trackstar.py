#Victoria Lu
#May 28, 2024
#trackstar.py
#This program creates an app with a login, home screen, and 4 other functions: workout templates, recipes you can add to, track team data, and upcoming meets

#######          PASSWORD: track           #########

#imports
import tkinter
from tkinter import *
from tkinter import messagebox, ttk
from tkinter import simpledialog
import random
import datetime as dt #time
import os #files
import webbrowser #open link
import math

#global variables
underlineFont = ("Genova", 12, "underline")
basicFont = ("Proxima Nova", 15)
adminPass = "track"

#data files and images sit next to this file, so always run from its folder
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# toNumber(value)
# @param: value:str or float
# @return: float
# This function turns a result like 12.5 or 5:10.2 (min:sec) into a number so results can be sorted
def toNumber(value):
    total = 0
    for part in str(value).split(":"):
        total = total*60 + float(part)
    return total

#screen parent class
class Screen():
    # __init__(self, wn, titleGiven, sw, sh, xPos, yPos)
    # @param: self, wn:window, titleGiven:str, sw:int, sh:int, xPos:int, yPos:int
    # @return: none
    # This function adds all elements at beginning
    def __init__(self, wn, titleGiven, sw, sh, xPos, yPos):
        self.win = wn
        self.win.title(titleGiven)
        location = f"{sw}x{sh}+{xPos}+{yPos}"
        self.win.geometry(location)
        #keep light mode on Macs because dark mode makes the text white on white
        try:
            self.win.update_idletasks() #window has to exist first
            self.win.tk.call("::tk::unsupported::MacWindowStyle", "appearance", self.win, "aqua")
        except TclError: #not on a Mac
            pass
        # self.win.configure(bg="#FEFAE0")
        
        #menu bar for ALL screens to switch around
        self.myMenu = Menu(wn)
        self.win.configure(menu = self.myMenu)
        fileMenu = Menu(self.myMenu)
        fileMenu.add_command(label = "Home", command = self.home)
        fileMenu.add_command(label = "Workout", command = self.workout)
        fileMenu.add_command(label = "Recipes", command = self.meal)
        fileMenu.add_command(label = "Team Data", command = self.admin)
        fileMenu.add_command(label = "Log out", command = self.login)
        fileMenu.add_command(label = "Exit", command = self.exit)
        self.myMenu.add_cascade(label = "File", menu=fileMenu)
        
    # exit(self)
    # @param: self
    # @return: none
    # This function exits screen
    def exit(self):
        self.win.quit()
        
    # home(self)
    # @param: self
    # @return: none
    # This function goes to home screen
    def home(self):
        self.win.withdraw()
        self.newScreen = Toplevel(self.win)
        self.win = Home(self.newScreen, "Home", 800, 800, 0, 0, self.user)
        
    # workout(self)
    # @param: self
    # @return: none
    # This function goes to workout screen
    def workout(self):
        self.win.withdraw()
        self.newScreen = Toplevel(self.win)
        self.win = Workout(self.newScreen, "Workout", 1000, 800, 0, 0, self.user, self.teamData)

    # admin(self)
    # @param: self
    # @return: none
    # This function goes to admin screen and requires a password
    def admin(self):
        self.password = simpledialog.askstring("Input", "Password:", parent=self.win, show="*")
        if (self.password == adminPass):
            self.win.withdraw()
            self.newScreen = Toplevel(self.win)
            self.win = Admin(self.newScreen, "Admin", 1070, 800, 0, 0, self.user, self.teamData)
        elif (self.password != None):
            showErrorBox = messagebox.showerror(message = "Wrong password!")
            
            
    # admin(self)
    # @param: self
    # @return: none
    # This function goes to admin screen without a password
    def adminNoPass(self):
        self.win.withdraw()
        self.newScreen = Toplevel(self.win)
        self.win = Admin(self.newScreen, "Admin", 1070, 800, 0, 0, self.user, self.teamData)
        
    # meal(self)
    # @param: self
    # @return: none
    # This function goes to recipes screen
    def meal(self):
        self.win.withdraw()
        self.newScreen = Toplevel(self.win)
        self.win = Meal(self.newScreen, "Meal", 1000, 800, 0, 0, self.user, self.teamData)
       
    # login(self)
    # @param: self
    # @return: none
    # This function goes to login screen 
    def login(self):
        self.win.withdraw()
        self.newScreen = Toplevel(self.win)
        self.win = Login(self.newScreen, "Login", 500, 300, 0, 0)

#stores user details object class
class User(object):
    # __init__(self,user, password, name)
    # @param: self, user:str, password:str, name:str
    # @return: none
    # This function adds all elements at creation of object
    def __init__(self, user, password, name):
        self.username = user
        self.password = password
        self.name = name
        self.team = False
    
    # __str__(self)
    # @param: self
    # @return: str
    # This function is an overloaded method for printing the object
    def __str__(self):
        return f"{self.username}\t{self.password}\t{self.name}\t{self.team}"
    
    
    # __gt__(self)
    # @param: self
    # @return: bool
    # This function is an overloaded method for comparing the object name length greter than
    def __gt__(self, User):
        if (len(self.name) > len(User.name)):
            return True
        else:
            return False
    
    # __lt__(self)
    # @param: self
    # @return: bool
    # This function is an overloaded method for comparing the object name length less than
    def __lt__(self, User):
        if (len(self.name) < len(User.name)):
            return True
        else:
            return False
        
    # __eq__(self)
    # @param: self
    # @return: bool
    # This function is an overloaded method for comparing the object name length equal to
    def __eq__(self, User):
        if (self.username == User.username and self.password == User.password):
            return True
        else:
            return False
    
    #object getters
    # getUsername(self)
    # @param: self
    # @return: self.username
    # This function is gets username of object
    def getUsername(self):
        return self.username
    #same for other getters but they get other attributes
    def getPassword(self):
        return self.password
    def getName(self):
        return self.name
    def getTeam(self):
        return self.team
    
    #object setters
    # setUsername(self)
    # @param: self, user:str
    # @return: none
    # This function is sets the username of object
    def setUsername(self, user):
        self.username = user
    #same for other setter but by changing different attributes
    def setPassword(self, password):
        self.password = password
    def setName(self, name):
        self.name = name
    def setTeam(self, team):
        self.team = team
        
#log in screen
class Login(Screen):
    # __init__(self, wn, titleGiven, sw, sh, xPos, yPos)
    # @param: self, wn, titleGiven, sw, sh, xPos, yPos
    # @return: none
    # This function adds all elements at beginning
    def __init__(self, wn, titleGiven, sw, sh, xPos, yPos):
        Screen.__init__(self, wn, titleGiven, sw, sh, xPos, yPos)
        self.wn = wn
        self.newUser = False
        self.showVar = False
        self.wn.configure(bg="lemon chiffon")

        #menu bar
        self.myMenu = Menu(wn)
        self.win.configure(menu = self.myMenu)
        fileMenu = Menu(self.myMenu)
        #add exit
        fileMenu.add_command(label = "Exit", command = self.exit)
        self.myMenu.add_cascade(label = "File", menu=fileMenu)
        
        #make frames
        frame1 = Frame(self.wn, width="300", height="300")
        frame11 = Frame(frame1, width="300", height="100")
        frame12 = Frame(frame1, width="300", height="100")
        frame13 = Frame(frame1, width="300", height="100")
        frame2 = Frame(self.wn, width="200", height="300")
        frame1.pack_propagate(0)
        frame1.pack(side=LEFT)
        frame11.pack_propagate(0)
        frame11.pack(side=TOP)
        frame13.pack_propagate(0)
        frame13.pack(side=BOTTOM)
        frame12.pack_propagate(0)
        frame12.pack(side=LEFT)
        frame2.pack_propagate(0)
        frame2.pack(side=RIGHT)
        
        #file reader
        reader = open("accounts.txt")
        rawdata = reader.readlines()
        reader.close()
        
        #store data in files
        self.data = []
        self.usernames = []
        
        for i in range(len(rawdata)):
            self.data.append(rawdata[i].split("\t"))
            self.usernames.append(rawdata[i].split("\t")[0])
        for i in range(len(self.data)):
            if ("\n" in self.data[i][-1]):
                check = self.data[i][-1]
                self.data[i][-1] = check[0:-1]
    
        #pack/grid all widgets on screen for log in
        self.title = Label(frame11, text="Log in", font=("Proxima Nova", 25, "bold"))
        self.title.pack(pady=(35, 0))
        
        self.error = Label(frame11, text="", fg="red", font=basicFont)
        self.error.pack(side=BOTTOM, anchor="w", padx=5)
        
        self.username_lb = Label(frame12, text="Username:", font=basicFont)
        self.username_lb.grid(row=0, column=0)
        
        self.usernameEntry = Entry(frame12)
        self.usernameEntry.grid(row=0, column=1)
        
        self.password_lb = Label(frame12, text="Password:", font=basicFont)
        self.password_lb.grid(row=1, column=0)
        
        self.passwordEntry = Entry(frame12, show="*")
        self.passwordEntry.grid(row=1, column=1)
        
        self.name_lb = Label(frame12, text="Full Name:", font=basicFont)
        self.name_lb.grid(row=2, column=0)
        self.name_lb.grid_remove()
        
        self.nameEntry = Entry(frame12)
        self.nameEntry.grid(row=2, column=1)
        self.nameEntry.grid_remove()
        
        self.eyeImage = PhotoImage(file="eye.gif")
        self.eye = Button(frame12, image=self.eyeImage, command=self.show)
        self.eye.grid(row=1, column=3)
        
        self.changeBtn = Label(frame13, text="Don't have an account? Register", font=underlineFont)
        self.changeBtn.pack(anchor="w", side=TOP, padx=5)
    
        self.submitBtn = Button(frame13, text="Log in", font=basicFont, command=self.go)
        self.submitBtn.pack(side=LEFT, padx=5, pady=(0, 20))
        
        #makes label into button by triggering events
        self.changeBtn.bind("<Button-1>", lambda event, tit=self.title, btn=self.changeBtn, btn2=self.submitBtn: self.change(event, tit, btn, btn2))
        self.changeBtn.bind("<Enter>", lambda event, btn=self.changeBtn: self.enter(event, btn))
        self.changeBtn.bind("<Leave>", lambda event, btn=self.changeBtn: self.leave(event, btn))
        
        #picks random background
        num = random.randint(1, 3)
        self.loginImage = PhotoImage(file=f"login{num}.gif")
        self.photo_label = Label(frame2, image = self.loginImage)
        self.photo_label.pack()
        
    
    # change(self, event, title, changeBtn, submitBtn)
    # @param: self, event, title:str, changeBtn:Label, submitBtn:Button
    # @return: none
    # changes screen from login to register or vice versa
    def change(self, event, title, changeBtn, submitBtn):
        if (self.newUser == False): #if on login screen
            self.error.configure(text="")
            #clear entries
            self.usernameEntry.delete(0, END)
            self.passwordEntry.delete(0, END)
            self.newUser = True
            #change labels/buttons
            title.configure(text="Register")
            changeBtn.configure(text="Have an account? Log in")
            submitBtn.configure(text="Create account")
            #add/remove necessary elements
            self.name_lb.grid(row=2, column=0)
            self.nameEntry.grid(row=2, column=1)
            self.eye.grid_remove()
            self.passwordEntry.configure(show="")

        else: #if on register and want to log in
            self.error.configure(text="")
            self.newUser = False
            self.usernameEntry.delete(0, END)
            self.passwordEntry.delete(0, END)
            title.configure(text="Log in")
            changeBtn.configure(text="Don't have an account? Register")
            submitBtn.configure(text="Log in")
            self.name_lb.grid_remove()
            self.nameEntry.grid_remove()
            self.eye.grid(row=1, column=3)
            self.passwordEntry.configure(show="*")
           
    # enter(self, event, changeBtn)
    # @param: self, event, changeBtn:Label
    # @return: none
    # triggered by entering label and changes cursor
    def enter(self, event, changeBtn):
        changeBtn.configure(cursor="hand2")

    # leave(self, event, changeBtn)
    # @param: self, event, changeBtn:Label
    # @return: none
    # triggered by leaving label and changes cursor
    def leave(self, event, changeBtn):
        changeBtn.configure(cursor="")
        
    # go(self)
    # @param: self
    # @return: none
    # triggered by submit button and logs in/registers
    def go(self):
        self.user = self.usernameEntry.get()
        self.password = self.passwordEntry.get()
        #read file
        reader = open("team.txt")
        rawdata = reader.readlines()
        reader.close()
        
        self.names = []
        #get team data and names of people
        for i in range(0,len(rawdata)):
            self.names.append(rawdata[i].split("\t")[0])
        
        #prevents error
        if (self.user == "" or self.password == ""):
            self.error.configure(text="Fill in all fields")
        else:
            if (self.newUser == False): #logging in
                if (self.user in self.usernames): #do they need to log in
                    if (self.password == self.data[self.usernames.index(self.user)][1]): #is their password correct
                        #initializes new User object with attributes
                        user = User(self.user, self.password, self.data[self.usernames.index(self.user)][2])
                        
                        if (self.data[self.usernames.index(self.user)][2] in self.names): #are they on the team
                            askYesNoBox = messagebox.askyesno(message = "You are in the team database. Would you like to sync data?")
                            if (askYesNoBox == True):
                                #changes object if they do want to sync data
                                user.setTeam(True)
                        
                        #home screen
                        self.win.withdraw()
                        self.newScreen = Toplevel(self.win)
                        self.win = Home(self.newScreen, "Home", 800, 800, 0, 0, user)
                    else: 
                        self.error.configure(text="Incorrect password")
                else:
                    self.error.configure(text="Username not registered")
                        
            else: #registering
                self.name = self.nameEntry.get()
                if (self.name == ""):
                    self.error.configure(text="Fill in all fields") #make sure no error
                else:
                    if (self.user in self.usernames):
                        self.error.configure(text="Username already registered! Sign in")
                    else:
                        #initializes new User object
                        user = User(self.user, self.password, self.name)
                        
                        #same thign as above
                        if (self.name in self.names):
                            askYesNoBox = messagebox.askyesno(message = "You are in the team database. Would you like to sync data?")
                            if (askYesNoBox == True):
                                user.setTeam(True)
                        
                        #writes to file to update users
                        writer = open("accounts.txt", "a")
                        writer.write(f"\n{self.user}\t{self.password}\t{self.name}")
                        writer.close()
                        
                        #make new folder for new user with 2 new files
                        os.makedirs(f"users/{self.user}", exist_ok=True)
                        writer = open(f"users/{self.user}/meals.txt", "w")
                        writer.close()
                        
                        writer = open(f"users/{self.user}/pbs.txt", "w")
                        writer.close()
                        
                        #home screen
                        self.win.withdraw()
                        self.newScreen = Toplevel(self.win)
                        self.win = Home(self.newScreen, "Home", 800, 800, 0, 0, user)
    
    # show(self)
    # @param: self
    # @return: none
    # This function shows/hides password          
    def show(self):
        if (self.showVar == False):
            self.passwordEntry.configure(show="") #changes the view
            self.showVar = True
        else:
            self.passwordEntry.configure(show="*")
            self.showVar = False
        
#home screen
class Home(Screen):
    # __init__(self, wn, titleGiven, sw, sh, xPos, yPos, user)
    # @param: self, wn, titleGiven:str, sw:int, sh:int, xPos:int, yPos:int, user:User
    # @return: none
    # This function adds all elements at beginning
    def __init__(self, wn, titleGiven, sw, sh, xPos, yPos, user):
        Screen.__init__(self, wn, titleGiven, sw, sh, xPos, yPos)
        self.wn = wn
        self.user = user
                       
        #makes frames 
        frame1 = Frame(self.wn, width="800", height="100", bg="#155928")
        frame2 = Frame(self.wn, width="800", height="700")
        
        frame1.pack_propagate(0)
        frame1.pack(side=TOP)
        frame2.pack_propagate(0)
        frame2.pack(side=BOTTOM)
    
        #read file
        reader = open("team.txt")
        rawdata = reader.readlines()
        reader.close()
        
        #store data in file here
        self.teamData = []
        self.names = []
        
        for i in range(0,len(rawdata)):
            self.teamData.append(rawdata[i].split("\t"))
            self.names.append(rawdata[i].split("\t")[0])
        for i in range(len(self.teamData)):
            if ("\n" in self.teamData[i][-1]):
                check = self.teamData[i][-1]
                self.teamData[i][-1] = check[0:-1]
                
        #sets background image as canvas
        self.bgImg = PhotoImage(file="bg.gif")
        
        self.canvas1 = Canvas(frame2, width = 800, 
                 height = 700) 
  
        self.canvas1.pack(fill = "both", expand = True) 
          
        self.canvas1.create_image( 0, 0, image = self.bgImg, anchor = "nw") 
        
        #creates and packs all widgets on screen including buttons leading to screens
        self.title = Label(frame1, text="TRACKSTAR", font=("Designer", 60), bg="#155928", fg="white")
        self.title.pack(side=LEFT, padx=30)
        
        self.signoutBtn = Button(frame1, text="Sign out", command=self.signOut, bg="#155928", font=("Helvetica", 15))
        self.signoutBtn.pack(side=RIGHT, padx=10)
        
        self.workoutImg = PhotoImage(file="workout.gif")
        self.button1_canvas = self.canvas1.create_image(190, 380, image = self.workoutImg)
        
        self.mealImg = PhotoImage(file="meal.gif")
        self.button2_canvas = self.canvas1.create_image(650, 300, image = self.mealImg)
        
        self.adminBtn = Button(frame2, text="Team Data", command=self.admin, font=("Cocogoose Light", 40), cursor="hand2")
        button1_canvas = self.canvas1.create_window(630, 630, window = self.adminBtn)
        
        #makes each canvas item clickable kike wokrout and meal
        self.canvas1.tag_bind(self.button1_canvas, "<Button-1>", lambda event: self.workoutEvent(event))
        self.canvas1.tag_bind(self.button2_canvas, "<Button-1>", lambda event: self.mealEvent(event))
        self.canvas1.tag_bind(self.button1_canvas, "<Enter>", lambda event: self.enter(event))
        self.canvas1.tag_bind(self.button1_canvas, "<Leave>", lambda event: self.leave(event))
        self.canvas1.tag_bind(self.button2_canvas, "<Enter>", lambda event: self.enter(event))
        self.canvas1.tag_bind(self.button2_canvas, "<Leave>", lambda event: self.leave(event))
        
    # signout(self)
    # @param: self
    # @return: none
    # This function goes to login screen
    def signOut(self):
        self.win.withdraw()
        self.newScreen = Toplevel(self.win)
        self.win = Login(self.newScreen, "Login", 500, 300, 0, 0)
        
    # workoutEvent(self, event)
    # @param: self, event
    # @return: none
    # This function goes to workout screen but is specialized because the binds need event as parameter
    def workoutEvent(self, event):
        self.win.withdraw()
        self.newScreen = Toplevel(self.win)
        self.win = Workout(self.newScreen, "Workout", 1000, 800, 0, 0, self.user, self.teamData)
        
    # mealEvent(self, event)
    # @param: self, event
    # @return: none
    # This function goes to event screen but is specialized because the binds need event as parameter
    def mealEvent(self, event):
        self.win.withdraw()
        self.newScreen = Toplevel(self.win)
        self.win = Meal(self.newScreen, "Meal", 1000, 800, 0, 0, self.user, self.teamData)
        
    # enter(self, event)
    # @param: self, event
    # @return: none
    # triggered by entering label and changes cursor
    def enter(self, event):
        self.canvas1.configure(cursor="hand2")

    # leave(self, event)
    # @param: self, event
    # @return: none
    # triggered by leaving label and changes cursor
    def leave(self, event):
        self.canvas1.configure(cursor="")

#workout screen
class Workout(Screen):
    # __init__(self, wn, titleGiven, sw, sh, xPos, yPos, user, teamData)
    # @param: self, wn, titleGiven:str, sw:int, sh:int, xPos:int, yPos:int, user:User, teamData:str[][]
    # @return: none
    # This function adds all elements at beginning
    def __init__(self, wn, titleGiven, sw, sh, xPos, yPos, user, teamData):
        Screen.__init__(self, wn, titleGiven, sw, sh, xPos, yPos)
        self.wn = wn
        self.user = user
        self.teamData = teamData #read in home screen
        
        self.date = dt.date.today() #get date today
        
        #frames
        frame1 = Frame(self.wn, width="300", height="800")
        frame2 = Frame(self.wn, width="700", height="800", bg="white")
        frame21 = Frame(frame2, width="700", height="100", bg="white")
        frame22 = Frame(frame2, width="150", height="450", bg="white")
        frame23 = Frame(frame2, width="550", height="450", bg="white")

        frame11 = Frame(frame1, width="300", height="100", bg="honeydew")
        frame12 = Frame(frame1, width="300", height="400", bg="honeydew")
        frame13 = Frame(frame1, width="300", height="300", bg="lemonchiffon")
        
        frame1.pack_propagate(0)
        frame1.pack(side=LEFT)
        frame11.pack_propagate(0)
        frame12.pack_propagate(0)
        frame13.pack_propagate(0)
        
        frame11.pack(side=TOP)
        frame13.pack(side=BOTTOM)
        frame12.pack(side=LEFT)
        
        frame2.pack_propagate(0)
        frame2.pack(side=RIGHT)
        
        frame21.pack_propagate(0)
        frame22.pack_propagate(0)
        frame23.pack_propagate(0)

        frame21.pack(side=TOP)
        frame23.pack(side=LEFT)
        frame22.pack(side=RIGHT)
        
        #reader
        reader = open(f"workouts.txt")
        rawdata = reader.readlines()
        reader.close()
        
        #store data from workouts in here
        self.workouts = []
        
        for i in range(1, len(rawdata)):
            self.workouts.append(rawdata[i].split("\t"))
        for i in range(len(self.workouts)):
            if ("\n" in self.workouts[i][-1]):
                check = self.workouts[i][-1]
                self.workouts[i][-1] = check[0:-1]
        
        #reader
        reader = open(f"users//{self.user.getUsername()}//pbs.txt")
        rawdata = reader.readlines()
        reader.close()
        
        #store data from this specific users pb file
        self.pbs = []
        self.myPbs = []
        
        for i in range(len(rawdata)):
            self.pbs.append(rawdata[i].split("\t"))
            self.myPbs.append(rawdata[i].split("\t")[0])
        for i in range(len(self.pbs)):
            if ("\n" in self.pbs[i][-1]):
                check = self.pbs[i][-1]
                self.pbs[i][-1] = check[0:-1]
        
        #meets reader
        reader = open("meets.txt")
        rawdata = reader.readlines()
        reader.close()
        self.meetData = []
        
        for i in range(1, len(rawdata)):
            self.meetData.append(rawdata[i].split("\t"))
        for i in range(len(self.meetData)):
            if ("\n" in self.meetData[i][-1]):
                check = self.meetData[i][-1]
                self.meetData[i][-1] = check[0:-1]
        
        temp = {} #Initializes dicitonary
        for i in self.meetData:
            #adds key, value to dictionaries date:meet name
            temp[dt.date(int(i[0].split()[2]), int(i[0].split()[0]), int(i[0].split()[1]))] = i[1]
                
        #DICTIONARY sorts thigns in dicitonary by their dates from earliest to latest
        self.meetDict = dict(sorted(temp.items()))
        
        #converts dicitonary to normal list so i can retrieve items by index bc you cant in dicitonary
        temp = []
        for k, v in self.meetDict.items():
            temp.append([k, v])
        self.meetData = temp
        
        #back to home button
        self.homeImg = PhotoImage(file = "home.gif")
        self.homeIcon = Button(frame11, image=self.homeImg, command=self.home, cursor="hand2")
        self.homeIcon.pack(anchor="w", padx=10, pady=10)
        
        #create and pack all widgets
        self.workout_title = Label(frame12, text="Track Circuits", font=("Genova", 35, "bold"), bg="honeydew")
        self.workout_title.pack()
        
        self.workoutslb = Label(frame12, text="", font=("Genova", 20), bg="honeydew")
        self.workoutslb.pack(pady=20)
        
        #add all workouts on screen with format
        textt = ""
        for n, i in enumerate(self.workouts):
            textt += f"{str(n+1)}. {i[0]}\n\n"
            
        self.workoutslb.config(text=textt)
        
        self.openWorkout =  Button(frame12, text="Start", font=("Genova", 30), command=self.startWorkout)
        self.openWorkout.pack(pady=10)
        
        self.newPbBtn = Button(frame13, text="NEW PB!", font=("Genova", 30), bg="lemon chiffon", command=self.pb)
        self.newPbBtn.pack(pady=100)
        
        self.circuitTitle = Label(frame21, text="", font=("Geneva", 30, "underline"), bg="white")
        self.circuitTitle.pack(pady=30)
        
        #arrow to click
        self.rightArrowImage = PhotoImage(file = "rightArrow.gif")
        self.rightArrow = Button(frame22, image = self.rightArrowImage, cursor="hand2", bg="white", command=self.next)
        
        #empty for now
        self.exercise = Label(frame23, text="", font=("Geneva", 30), bg="white")
        self.exercise.pack(pady=(150, 10))
        
        self.amount = Label(frame23, text="", font=("Geneva", 30), bg="white")
        self.amount.pack(pady=10)
        
        self.weight = Label(frame23, text="", font=("Geneva", 30), bg="white")
        self.weight.pack(pady=10)
        
    # startWorkout(self)
    # @param: self
    # @return: none
    # This function is triggered by start workout and woll configure everything for first exericse
    def startWorkout(self):
        #gets which circuit they want to do
        self.circuitNum = simpledialog.askinteger("Input", "Which number workout?", parent=self.win, minvalue=1, maxvalue=len(self.workouts))
        go = True
        try:
            self.circuitNum -= 1
        except: 
            go = False
        
        if (go == True):  
            self.exerciseNum = 0
            self.intense = True
                
            #show arrow
            self.rightArrow.pack(side=RIGHT, padx=10)
            if (self.getMeet() != False and self.user.getTeam()): #if a meet is coming up
                showInfoBox = messagebox.showinfo(message = f"{self.getMeet()} meet is in less than a week! Intensity of workout should be lowered")
                self.intense = False #changes intensity to be easier
            #changes everything on screen for this workout
            self.circuitTitle.configure(text=self.workouts[self.circuitNum][0])
            self.exercise.configure(text=self.workouts[self.circuitNum][self.exerciseNum*3+1]) #correct index because they are all in one list
            if (self.intense == False):
                try: #might not work bc of s or min in string
                    temp = self.workouts[self.circuitNum][self.exerciseNum*3+2].split("x")
                    #changes intensity by multiplying by smaller factor
                    self.amount.configure(text=f"{math.ceil(int(temp[0])*0.6)}x{math.ceil(int(temp[1])*0.8)}")
                except:
                    self.amount.configure(text=self.workouts[self.circuitNum][self.exerciseNum*3+2])
            else:
                self.amount.configure(text=self.workouts[self.circuitNum][self.exerciseNum*3+2])
            self.weight.configure(text=self.workouts[self.circuitNum][self.exerciseNum*3+3])

    # pb(self)
    # @param: self
    # @return: none
    # This function tracks and sets any desired pb of user
    def pb(self):
        #gets user inputs
        
        try:
            self.pbName = simpledialog.askstring("Input", "What PB do you want to track?", parent=self.win).title()
            self.pbValue = simpledialog.askfloat("Input", "What was your PB? (time, distance, weight, reps, ...)", parent=self.win)
            if (len(self.pbName) > 0): #make sure they enetred soemthing
                if (self.pbName in self.myPbs): #already part of user file
                    index = self.myPbs.index(self.pbName)
                    self.pbs.insert(index, [self.pbName, self.pbValue])
                    self.pbs.pop(index+1)
                else: #new
                    self.pbs.append([self.pbName, self.pbValue])
                #write tp users pb file
                writer = open(f"users//{self.user.getUsername()}//pbs.txt", "w")
                for i in self.pbs:
                    for j in i:
                        writer.write(str(j) +"\t")
                    if (i != self.pbs[-1]):
                        writer.write("\n")
                writer.close()
                #if they want to sync their data
                if (self.user.getTeam() == True):
                    for number, i in enumerate(self.teamData): #loops through team data for each person and their data
                        temp = i.copy()
                        if (i[0] == self.user.getName()): #check if its them
                            for num, j in enumerate(i): #loops through each persons data
                                if (j == self.pbName): #check if this is their event
                                    #change their pb in team data
                                    temp.insert(num+1, self.pbValue)
                                    temp.pop(num+2)
                                    self.teamData.insert(number, temp)
                                    self.teamData.pop(number+1)
                                    #write updates to team data
                                    writer = open(f"team.txt", "w")
                                    for i in self.teamData:
                                        for j in i:
                                            writer.write(f"{str(j)}\t")
                                        if (i != self.teamData[-1]):
                                            writer.write("\n")
                                    writer.close()
                                    #success message
                                    showInfoBox = messagebox.showinfo(message = f"Succesfully updated track team database with your PB for {self.pbName}!")
            else:
                showErrorBox = messagebox.showerror(message = "Error!")
        except:
            pass
    
    # next(self)
    # @param: self
    # @return: none
    # This function goes to next exerices by increaing exerciseNum
    def next(self):
        self.exerciseNum += 1
        try: #might not wokr because index out of range if no next workout
            #same as start except exerciseNum changed so indexes change and they get different exercises
            self.exercise.configure(text=self.workouts[self.circuitNum][self.exerciseNum*3+1])
            if (self.intense == False):
                try:
                    temp = self.workouts[self.circuitNum][self.exerciseNum*3+2].split("x")
                    self.amount.configure(text=f"{math.ceil(int(temp[0])*0.6)}x{math.ceil(int(temp[1])*0.8)}")
                except:
                    self.amount.configure(text=self.workouts[self.circuitNum][self.exerciseNum*3+2])
            else:
                self.amount.configure(text=self.workouts[self.circuitNum][self.exerciseNum*3+2])
            self.weight.configure(text=self.workouts[self.circuitNum][self.exerciseNum*3+3])
        except:
            #finished workout
            self.exercise.configure(text="Good job you killed that workout!")
            self.amount.configure(text="")
            self.weight.configure(text="")
            self.rightArrow.pack_forget()
            
    # getMeet(self)
    # @param: self
    # @return: none
    # This function gets the name of a meet within the next week or returns false if there is none
    def getMeet(self):
        for i in self.meetData:
            if (i[0] > self.date and (i[0]-self.date).days < 7): #comparing dates with datetime
                return i[1]
        return False

#recipes screen
class Meal(Screen):
    # __init__(self, wn, titleGiven, sw, sh, xPos, yPos, user, teamData)
    # @param: self, wn, titleGiven:str, sw:int, sh:int, xPos:int, yPos:int, user:User, teamData:str[][]
    # @return: none
    # This function adds all elements at beginning
    def __init__(self, wn, titleGiven, sw, sh, xPos, yPos, user, teamData):
        Screen.__init__(self, wn, titleGiven, sw, sh, xPos, yPos)
        self.wn = wn
        self.user = user
        self.myPage = True
        self.teamData = teamData
        
        #state variable
        self.r1 = IntVar()
        
        #frames
        frame1 = Frame(self.wn, width="400", height="800", bg="white")
        frame2 = Frame(self.wn, width="600", height="800", bg="#c2e3aa")
        
        frame1.pack_propagate(0)
        frame1.pack(side=LEFT)
        frame2.pack_propagate(0)
        frame2.pack(side=RIGHT)
        
        #add elements to menu
        editMenu = Menu(self.myMenu)
        editMenu.add_command(label = "Add Recipe", command = self.addRecipe)
        editMenu.add_command(label = "Delete Recipe", command = lambda val=frame1: self.deleteRecipe(frame1))
        self.myMenu.add_cascade(label = "Edit", menu=editMenu)
        
        viewMenu = Menu(self.myMenu)
        viewMenu.add_command(label = "My Recipes", command =lambda val=frame1: self.myRecipes(frame1))
        viewMenu.add_command(label = "Other Recipes", command =lambda val=frame1: self.otherRecipes(frame1))
        self.myMenu.add_cascade(label = "View", menu=viewMenu)
        
        #reader
        reader = open(f"users//{self.user.getUsername()}//meals.txt")
        rawdata = reader.readlines()
        reader.close()
        
        #stores users own recipes jhere
        self.data = []
        self.recipes = []
        
        for i in range(0, len(rawdata)):
            self.data.append(rawdata[i].split("\t"))
            self.recipes.append(rawdata[i].split("\t")[0])
        for i in range(len(self.data)):
            if ("\n" in self.data[i][-1]):
                check = self.data[i][-1]
                self.data[i][-1] = check[0:-1]

        #reader
        reader = open(f"exampleRecipes.txt")
        rawdata = reader.readlines()
        reader.close()
        
        #stores exmple recipes here
        self.exampleData = []
        self.exampleRecipes = []
        
        for i in range(len(rawdata)):
            self.exampleData.append(rawdata[i].split("\t"))
            self.exampleRecipes.append(rawdata[i].split("\t")[0])
        for i in range(len(self.exampleData)):
            if ("\n" in self.exampleData[i][-1]):
                check = self.exampleData[i][-1]
                self.exampleData[i][-1] = check[0:-1]
        
        #configure empty recipe buttons
        self.recipeButtons = []
        for i in range(10):
            self.but = Radiobutton(frame1, variable=self.r1, value = i, font=("Genova", 25), bg="white")
            self.recipeButtons.append(self.but)
        
        #other widgets
        self.homeImg = PhotoImage(file = "home.gif")
        self.homeIcon = Button(frame1, image=self.homeImg, command=self.home, cursor="hand2")
        self.homeIcon.pack(anchor="w", padx=20, pady=10)
        
        self.title = Label(frame1, text="Your Saved Recipes", font=("Genova", 35, "bold"), bg="white")
        self.title.pack(side=TOP, anchor="w", padx=20, pady=(10, 20))
        
        #don't pack yet
        self.no_lb = Label(frame1, text="You have no saved recipes. \nAdd a recipe or view some of our examples!", font=("Genova", 15), bg="white")
        self.openBtn = Button(frame1, text="Open Recipe", font=("Helvetica", 20), command=self.openRecipe)


        self.smoothieImg = PhotoImage(file = "smoothie.gif")
        self.smoothie = Label(frame1, image=self.smoothieImg, bg="white")
        
        #add recipes if they have
        if (len(self.recipes) > 0):
            for i in range(len(self.recipes)):
                self.recipeButtons[i] = Radiobutton(frame1, text = self.recipes[i], variable=self.r1, value = i, font=("Genova", 25), bg="white")
                self.recipeButtons[i].pack(anchor="w", padx=20, pady=5)
            self.openBtn.pack(anchor="w", pady=(10, 0), padx=20)
            self.smoothie.pack(anchor="w", padx=20, pady=10)
        else:
            self.no_lb.pack(anchor="w", padx=20)
            
        #empty, change later
        self.recipeTitle = Label(frame2, text="", font=("Genova", 30, "bold"), bg="#c2e3aa")
        self.recipeTitle.pack(side=TOP, anchor="w", padx=10, pady=(85, 0))
        
        self.ingredients_lb = Label(frame2, text="", font=("Genova", 25), justify=LEFT, bg="#c2e3aa")
        self.ingredients_lb.pack(anchor="w", padx=10, pady=(10, 25))
        
        self.instructions_lb = Label(frame2, text="", font=("Genova", 20), justify=LEFT, bg="#c2e3aa")
        self.instructions_lb.pack(anchor="w", padx=10)
        
    # addRecipe(self)
    # @param: self
    # @return: none
    # This function triggered by menu button and adds recipe by going to add recipe screen
    def addRecipe(self):
        if (len(self.recipes) > 9):
            error = messagebox.showerror(message="Too many recipes added!")
        else:
            self.win.withdraw()
            self.newScreen = Toplevel(self.win)
            self.win = AddRecipe(self.newScreen, "Add Recipe", 300, 500, 0, 0, self.user, self.teamData, len(self.recipes))
    
    # myRecipes(self)
    # @param: self, frame1:Frame
    # @return: none
    # This function goes to my recipes page and triggered by menu button, adds all my own recipes again
    def myRecipes(self, frame1):
        self.myPage = True
        self.title.configure(text="My Saved Recipes")
        for i in self.recipeButtons:
            #remove from screen
            i.pack_forget()
        #remove then pack later so its in the right order
        self.openBtn.pack_forget()
        self.smoothie.pack_forget()
        self.recipeButtons = []
        
        if (len(self.recipes) > 0):
            #add radio buttons of recipes
            for i in range(10):
                self.but = Radiobutton(frame1, variable=self.r1, value = i, font=("Genova", 25), bg="white")
                self.recipeButtons.append(self.but)
                
            for i in range(len(self.recipes)):
                    self.recipeButtons[i] = Radiobutton(frame1, text = self.recipes[i], variable=self.r1, value = i, font=("Genova", 25), bg="white")
                    self.recipeButtons[i].pack(anchor="w", padx=20, pady=5)
            self.openBtn.pack(anchor="w", pady=(10, 0), padx=20)
            self.smoothie.pack(anchor="w", padx=20, pady=10)
        else:
            self.no_lb.pack(anchor="w", padx=20)
            self.ingredients_lb.configure(text="")
            self.instructions_lb.configure(text="")
            self.recipeTitle.configure(text="")
            
    # otherRecipes(self, frame1)
    # @param: self, frame1:Frame
    # @return: none
    # This function shows example recipes
    def otherRecipes(self, frame1):
        self.r1.set(0)
        self.no_lb.pack_forget()
        self.myPage = False
        self.title.configure(text="Example Recipes")
        
        #remove all buttons
        for i in self.recipeButtons:
            #remove from screen
            i.pack_forget()
        self.openBtn.pack_forget()
        self.smoothie.forget()
        self.recipeButtons = []
        #add empty ones again
        for i in range(10):
            self.but = Radiobutton(frame1, variable=self.r1, value = i, font=("Genova", 25), bg="white")
            self.recipeButtons.append(self.but)
            
        #change empty ones
        for i in range(len(self.exampleRecipes)):
                self.recipeButtons[i] = Radiobutton(frame1, text = self.exampleRecipes[i], variable=self.r1, value = i, font=("Arial", 25), bg="white")
                self.recipeButtons[i].pack(anchor="w", padx=20, pady=5)
        self.openBtn.pack(anchor="w", pady=(10, 0), padx=20)
        self.smoothie.pack(anchor="w", padx=20, pady=10)
    
    # deleteRecipe(self, frame1)
    # @param: self, frame1:Frame
    # @return: none
    # This function deletes a recipe
    def deleteRecipe(self, frame1):
        #delete from meals
        if (self.myPage == True):
            self.delete = simpledialog.askinteger("Input", "Which number recipe?", parent=self.win, minvalue=1, maxvalue=len(self.recipes))
            if (type(self.delete) == int):
            
                self.recipes.pop(self.delete-1)
                self.data.pop(self.delete-1)
                
                #update writer file
                writer = open(f"users//{self.user.getUsername()}//meals.txt", "w")
                for i in self.data:
                    for j in i:
                        writer.write(j+"\t")
                    if (i != self.data[-1]):
                        writer.write("\n")
                writer.close()
                
                for i in self.recipeButtons:
                    i.pack_forget()
                self.openBtn.pack_forget()
                self.smoothie.pack_forget()
                self.recipeButtons = []
                
                #create buttons again
                for i in range(10):
                    self.but = Radiobutton(frame1, variable=self.r1, value = i, font=("Genova", 25), bg="white")
                    self.recipeButtons.append(self.but)
                    
                for i in range(len(self.recipes)):
                        self.recipeButtons[i] = Radiobutton(frame1, text = self.recipes[i], variable=self.r1, value = i, font=("Genova", 25), bg="white")
                        self.recipeButtons[i].pack(anchor="w", padx=20, pady=5)
                self.openBtn.pack(anchor="w", pady=(10, 0), padx=20)
                self.smoothie.pack(anchor="w", padx=20, pady=10)
        else: #on example recipes page
            error = messagebox.showerror(message="You can only delete your saved recipes!")
        
    # openRecipe(self)
    # @param: self,
    # @return: none
    # This function is triggered by submit button and opens the recipe
    def openRecipe(self):
        #example recipe or saved
        if (self.myPage == True):
            recipe = self.data[self.r1.get()]
            
        else:
            recipe = self.exampleData[self.r1.get()]
            
        #scale font size
        fontsize = 25
        if (len(recipe[1]) > 150):
            fontsize = int(4000/len(recipe[1]))
            
        #change ingredients label
        self.recipeTitle.configure(text=recipe[0])
        self.ingredients_lb.configure(text="Ingredients:\n\n"+recipe[1].replace(";", "\n\n"), font=("Genova", fontsize))
        
        instructions= ""
        
        #for formatting
        plswork = ""
        for i in recipe[2].split("+"):
            plswork += i
            plswork += "\n"
        recipe[2] = plswork
            
        #also for formatting
        recipe[2].replace("+", "\n")
        for i in recipe[2].split(";"):
            temp = ""
            for j in i.split("."): 
                temp += j
                if (len(j) > 30):
                    temp += "\n"
            
            instructions += temp+"\n\n"
            
        #get length of longest line
        max = 0
        for j in instructions.split("\n"):
            if (len(j) > max):
                max = len(j)
        fontsize = 15
        #scale based on length of longest line
        if (max > 60):
            fontsize = int(1150/max)
            
        #finally change instructions
        self.instructions_lb.configure(text="Instructions:\n\n"+instructions, font=("Genova", fontsize))
        
#add recipe screen when add recipe
class AddRecipe(Screen):
    # __init__(self, wn, titleGiven, sw, sh, xPos, yPos, user, teamData, recipes)
    # @param: self, wn, titleGiven:str, sw:int, sh:int, xPos:int, yPos:int, user:User, teamData:str[][], recipes:str[]
    # @return: none
    # This function adds all elements at beginning
    def __init__(self, wn, titleGiven, sw, sh, xPos, yPos, user, teamData, recipes):
        Screen.__init__(self, wn, titleGiven, sw, sh, xPos, yPos)
        self.wn = wn
        self.wn.configure(bg="#FFFFC2")
        self.user = user
        self.teamData = teamData
        self.recipes = recipes
        
        #create and pack all widgets
        self.title_lb = Label(wn, text="Recipe name:", font=("cream", 15), bg="#FFFFC2")
        self.title_lb.pack(anchor="w", padx=10, pady=(10, 0))
        
        self.titleEntry = Entry(wn, font=("Noteworthy", 20))
        self.titleEntry.pack(anchor="w", padx=10, fill=X)
        
        self.ing_lb = Label(wn, text="Ingredients:", font=("cream", 15), bg="#FFFFC2")
        self.ing_lb.pack(anchor="w", padx=10, pady=10)
        
        self.ingredients = Text(wn, font = ("Noteworthy", 15), width=30, height=5)
        self.ingredients.pack(anchor="w", padx=10, fill=X)
        
        
        self.inst_lb = Label(wn, text="Instructions:", font=("cream", 15), bg="#FFFFC2")
        self.inst_lb.pack(anchor="w", padx=10, pady=10)
        
        self.instructions = Text(wn, font = ("Noteworthy", 15), width=30, height=5)
        self.instructions.pack(anchor="w", padx=10, fill=X)
        
        self.submitButton = Button(wn, text="Submit", command=self.submit, bg="#FFFFC2")
        self.submitButton.pack(fill=X, pady=(5, 0), padx=10)
        
        self.cancelButton = Button(wn, text="Cancel", command=self.cancel, bg="#FFFFC2")
        self.cancelButton.pack(fill=X, padx=10)
        
    # submit(self)
    # @param: self
    # @return: none
    # This function gets all uyser inputs and adds the recipe to show in main recipe screen
    def submit(self):
        #make sure evrything filled out
        if (len(self.ingredients.get(1.0, END))>1 and len(self.instructions.get(1.0, END))>1 and len(self.titleEntry.get())>0):
            if (len(self.instructions.get(1.0, END))>500 or len(self.ingredients.get(1.0, END))>300):
                self.confirm = messagebox.askyesno(message = f"Your recipe is a bit long and may not fit... Would you still like to continue?")
                #warn user
                if (self.confirm == True):
                    ingredientsFormat = self.ingredients.get(1.0, END).replace("\n", ";")
                    ingredientsFormat = ingredientsFormat[:-1]
                    instructionsFormat = self.instructions.get(1.0, END).replace("\n", ";")
                    instructionsFormat = instructionsFormat[:-1]
                    
                    #write to file so Meal screen can read in init
                    writer = open(f"users//{self.user.getUsername()}//meals.txt", "a")
                    #make sure not to add extra lines
                    if (self.recipes != 0):
                        writer.write(f"\n{self.titleEntry.get()}\t{ingredientsFormat}\t{instructionsFormat}")
                    else:
                        writer.write(f"{self.titleEntry.get()}\t{ingredientsFormat}\t{instructionsFormat}")
                    writer.close()
                    
                    #go to meal screen
                    self.win.withdraw()
                    self.newScreen = Toplevel(self.win)
                    self.win = Meal(self.newScreen, "Meal", 1000, 800, 0, 0, self.user, self.teamData)
            else:
                #same as above
                ingredientsFormat = self.ingredients.get(1.0, END).replace("\n", ";")
                ingredientsFormat = ingredientsFormat[:-1] #remove colon at end
                instructionsFormat = self.instructions.get(1.0, END).replace("\n", ";")
                instructionsFormat = instructionsFormat[:-1]
                
                writer = open(f"users//{self.user.getUsername()}//meals.txt", "a")
                if (self.recipes != 0):
                    writer.write(f"\n{self.titleEntry.get()}\t{ingredientsFormat}\t{instructionsFormat}")
                else:
                    writer.write(f"{self.titleEntry.get()}\t{ingredientsFormat}\t{instructionsFormat}")
                writer.close()
                
                self.win.withdraw()
                self.newScreen = Toplevel(self.win)
                self.win = Meal(self.newScreen, "Meal", 1000, 800, 0, 0, self.user, self.teamData)
        else:
            error = messagebox.showerror(message="Fill in all fields!")
    
    # cancel(self)
    # @param: self
    # @return: none
    # This function lets the user go back without adding a recipe
    def cancel(self):
        self.win.withdraw()
        self.newScreen = Toplevel(self.win)
        self.win = Meal(self.newScreen, "Meal", 1000, 800, 0, 0, self.user, self.teamData)
        
    
#admin screen
class Admin(Screen):
    # __init__(self, wn, titleGiven, sw, sh, xPos, yPos, user, teamData)
    # @param: self, wn, titleGiven:str, sw:int, sh:int, xPos:int, yPos:int, user:User, teamData:str[]
    # @return: none
    # This function adds all elements at beginning
    def __init__(self, wn, titleGiven, sw, sh, xPos, yPos, user, data):
        Screen.__init__(self, wn, titleGiven, sw, sh, xPos, yPos)
        self.wn = wn
        self.user = user
        self.teamData = data
        self.font = ("Genova", 15)
        self.wn.config(bg="white")

        #frames
        frame1 = Frame(self.wn, width="1000", height="100", bg="white")
        frame2 = Frame(self.wn, width="1000", height="700", bg="white")
        frame3 = Frame(self.wn, width="70", height="800", bg="green")
        
        frame3.pack_propagate(0)
        frame3.pack(side=LEFT)
        frame1.pack_propagate(0)
        frame1.pack(side=TOP)
        frame2.pack_propagate(0)
        frame2.pack(side=BOTTOM)
        
        #constants to use later
        self.levels = ["Any Level", "Novice", "Junior", "Senior"]
        self.events = ["Any Event", "Long Jump", "Triple Jump", "High Jump", "Pole Vault", "Shotput", "Javelin", "Discus", "100m", "200m", "400m", "800m", "1500m", "Steeple", "S Hurdles", "M Hurdles"]

        #add to menu bar
        viewMenu = Menu(self.myMenu)
        viewMenu.add_command(label = "Show Top 3", command = self.showTop)
        self.myMenu.add_cascade(label = "View", menu=viewMenu)
        
        #canvas for background colour
        self.canvas1 = Canvas(frame3, width = 70, 
                 height = 800, bg="green") 
  
        self.canvas1.pack(fill = "both", expand = True) 
                          
        #very left part of screen for meet calendar
        self.calendarImg = PhotoImage(file = "calendar.gif")
        self.side = self.canvas1.create_image(35, 400, image = self.calendarImg) 
        
        #bind events to button
        self.canvas1.tag_bind(self.side, "<Button-1>", lambda event: self.calendar(event))
        self.canvas1.tag_bind(self.side, "<Enter>", lambda event: self.enter(event))
        self.canvas1.tag_bind(self.side, "<Leave>", lambda event: self.leave(event))

        #home button to go back
        self.homeImg = PhotoImage(file = "home.gif")
        self.homeIcon = Button(frame1, image=self.homeImg, command=self.home, cursor="hand2")
        self.homeIcon.grid(column=0, row=0, padx=10)
        
        self.name_lb = Label(frame1, text="Name:", font=self.font, bg="white")
        self.name_lb.grid(column=1, row=0, padx=2, pady=30)
        
        self.searchEntry = Entry(frame1, font=self.font)
        self.searchEntry.grid(column=2, row=0, pady=30)
        
        self.searchImg = PhotoImage(file="search.gif")
        self.searchBtn = Button(frame1, image=self.searchImg, command=self.search)
        self.searchBtn.grid(column=3, row=0, pady=25)
        
        #drop down menus to select
        self.dropLevel = ttk.Combobox(frame1 , state="readonly", values=self.levels) 
        self.dropLevel.bind('<<ComboboxSelected>>', self.change)    

        self.dropLevel.grid(column=4, row=0, padx=10, pady=30)
        self.dropLevel.set("Any Level")
        
        self.dropEvent = ttk.Combobox(frame1 , state="readonly", values=self.events) 
        self.dropEvent.bind('<<ComboboxSelected>>', self.change)    

        self.dropEvent.grid(column=5, row=0, padx=10, pady=30)
        self.dropEvent.set("Any Event")
        
        self.viewBtn = Button(frame1, text="View Whole Team", font=("Genova", 15), command=self.everyone)
        self.viewBtn.grid(column=6, row=0)

        #Text box for all data
        columns = Text(frame2, font=("Genova", 18), bg="lightgreen", width=400, height=1.5)
        #add columns labels from teamData to top 
        for k, i in enumerate(self.teamData[0]): 
            if (k==1):
                columns.insert(END, "\t")
            columns.insert(END, i)
            columns.insert(END, "\t  ")
        
        columns.pack(padx=(20, 35))
        columns.configure(state=DISABLED)
        
        #scroll bar on side for text box
        v = Scrollbar(frame2, orient='vertical')
        v.pack(side=RIGHT, fill='y')
    
        self.text = Text(frame2, font=("Genova", 18), yscrollcommand=v.set, bg="white", width=500, height=600)
        
        #put all data in text box
        self.changeText(self.teamData[1:])
        
        v.config(command=self.text.yview)
        self.text.pack(padx=20)
        
    # showTop(self)
    # @param: self
    # @return: none
    # This function is triggered by menu bar and shows top 3 for an event
    def showTop(self):
        self.searchEntry.delete(0, END)
        level = self.dropLevel.get()
        event = self.dropEvent.get()
        #field events specifically because they are reverse to track events
        fieldEvents = ["Triple Jump", "Long Jump", "High Jump", "Pole Vault", "Shotput", "Javelin", "Discus"]
        
        if (event == "Any Event"): #make sure event is selected
            showErrorBox = messagebox.showerror(message = "Pick an event to show the top 3 athletes!")
        else:
            temp = []
            scores = {} #dictionary to sort easier
            inc = 0
            for k, i in enumerate(self.teamData[1:]): #loop through data for each person
                if (level == "Any Level" or level == i[1]): #if the level is correct if the user selected it
                    if (event in i): #if the person it is on in the loop does the event
                        temptemp = i[i.index(event)+1] #score for that event
                        scores[inc] = toNumber(temptemp)
                        #change order so that selected event appears first so it looks betetr
                        temptemptemp = i.copy()
                        temptemptemp.remove(event)
                        temptemptemp.remove(temptemp)
                        temptemptemp.insert(2, event)
                        temptemptemp.insert(3, temptemp)
                        temp.append(temptemptemp)
                        inc +=1 #increase index so changes score dictionary next time
            actual = [] #actual list to use to update
            b = sorted(scores.items(), key=lambda x: x[1])
            #sort dicitonary
            if (event in fieldEvents):
                b.reverse() #reverse because field events you want a higher number but running you want a lower seconds
            for i in b[0:3]: #only top 3
                actual.append(temp[i[0]])
            self.changeText(actual) #update text in text box
    
    # change(self, event)
    # @param: self, event
    # @return: none
    # This function is triggered by if any of the dropdowns are changed and will change displayed data accordingly
    def change(self, event):
        name = self.searchEntry.get().title()
        level = self.dropLevel.get()
        event = self.dropEvent.get()
        
        temp = []
        
        #loop thorugh team data
        for i in self.teamData[1:]:
            if (i[0] == name or name == ""): #if they entered a name if it matches
                if (level == "Any Level" or level == i[1]): #if they entered level matches
                    if (event == "Any Event"): 
                        #if event is any then add just this person with the event to display
                        temp.append(i)
                    elif (event in i): 
                        #if user chose a specific event and the person it is looping through does the event, then
                        #change display so the chosen event is shown first
                        temptemp = i[i.index(event)+1]
                        temptemptemp = i.copy()
                        temptemptemp.remove(event)
                        temptemptemp.remove(temptemp)
                        temptemptemp.insert(2, event)
                        temptemptemp.insert(3, temptemp)
                        temp.append(temptemptemp)
        
        #update text
        self.changeText(temp)
        
    # search(self)
    # @param: self
    # @return: none
    # This function is triggered byt he search button and is very similar to change function except it does not need event
    def search(self):
        name = self.searchEntry.get().title()
        level = self.dropLevel.get()
        event = self.dropEvent.get()
        
        #make sure name entered
        if (len(name.split()) != 2):
            showErrorBox = messagebox.showerror(message = "Enter full name of the person you want to search!")
        else:
            temp = []
            
            #loop through team data
            for i in self.teamData[1:]:
                if (i[0] == name):
                    #same thign as change function checks if the user matches and if so adds them to temp
                    if (level == "Any Level" or level == i[1]):
                        if (event == "Any Event"):
                            temp.append(i)
                        elif (event in i):
                            #changes order of events displayed again
                            temptemp = i[i.index(event)+1]
                            temptemptemp = i.copy()
                            temptemptemp.remove(event)
                            temptemptemp.remove(temptemp)
                            temptemptemp.insert(2, event)
                            temptemptemp.insert(3, temptemp)
                            temp.append(temptemptemp)
                            
            #update               
            self.changeText(temp)
        
    # changeText(self, input)
    # @param: self, input:str[][]
    # @return: none
    # This function updates text box to show input
    def changeText(self, input):
        #clear current text
        self.text.configure(state=NORMAL) #make editable jsut to add info
        self.text.delete(1.0, END)
        #write to text
        try:
            for i in input:
                for k, j in enumerate(i):
                    self.text.insert(END, j)
                    if (k==0):
                        self.text.insert(END, "\t") #make spacing right
                    self.text.insert(END, "\t")
                #adds lines in between
                text = "-"*130
                self.text.insert(END, f"{text}\n")
        except:
            pass
        if (input == []): #if it doesn't work
            self.text.insert(END, "\n\nNo results found")
        self.text.configure(state=DISABLED) #not editable anymore
        
    # everyone(self)
    # @param: self
    # @return: none
    # This function is triggered by button and shows whole team again
    def everyone(self):
        #resets everything
        self.changeText(self.teamData[1:])
        self.searchEntry.delete(0, END)
        self.dropEvent.set("Any Event")
        self.dropLevel.set("Any Level")
        
    # calendar(self, event)
    # @param: self, event
    # @return: none
    # This function goes to the meet calendar
    def calendar(self, event):
        self.wn.withdraw()
        self.newScreen = Toplevel(self.win)
        self.win = Calendar(self.newScreen, "Calendar", 1000, 800, 0, 0, self.user, self.teamData)
        
    # enter(self, event)
    # @param: self, event
    # @return: none
    # triggered by entering label and changes cursor
    def enter(self, event):
        self.canvas1.configure(cursor="hand2")

    # leave(self, event)
    # @param: self, event
    # @return: none
    # triggered by leaving label and changes cursor
    def leave(self, event):
        self.canvas1.configure(cursor="")
        
#calendar screen      
class Calendar(Screen):
    # __init__(self, wn, titleGiven, sw, sh, xPos, yPos, user, data)
    # @param: self, wn, titleGiven:str, sw:int, sh:int, xPos:int, yPos:int, user:User, data:str[]
    # @return: none
    # This function adds all elements at beginning
    def __init__(self, wn, titleGiven, sw, sh, xPos, yPos, user, data):
        Screen.__init__(self, wn, titleGiven, sw, sh, xPos, yPos)
        self.wn = wn
        self.user = user
        self.teamData = data
        
        #frames
        frame1 = Frame(self.wn, width="1000", height="150", bg="#f0554d")
        frame11 = Frame(frame1, width="1000", height="100", bg="#f0554d")
        frame12 = Frame(frame1, width="1000", height="50", bg="#f0554d")

        frame2 = Frame(self.wn, width="1000", height="650")
        frame21 = Frame(frame2, width="150", height="650", bg="white")
        frame22 = Frame(frame2, width="700", height="650", bg="white")
        frame23 = Frame(frame2, width="150", height="650", bg="white")
        
        frame1.pack_propagate(0)
        frame1.pack(side=TOP)
        frame11.pack_propagate(0)
        frame11.pack(side=TOP)
        frame12.pack_propagate(0)
        frame12.pack(side=BOTTOM)
        
        frame2.pack_propagate(0)
        frame2.pack(side=BOTTOM) 
        frame21.pack_propagate(0)
        frame21.pack(side=LEFT)
        frame23.pack(side=RIGHT)
        frame23.pack_propagate(0)
        frame22.pack_propagate(0)
        frame22.pack(side=BOTTOM)
        
        #read file
        reader = open("meets.txt")
        rawdata = reader.readlines()
        reader.close()
        
        #store data
        self.meetData = []
        
        for i in range(1, len(rawdata)):
            self.meetData.append(rawdata[i].split("\t"))
        for i in range(len(self.meetData)):
            if ("\n" in self.meetData[i][-1]):
                check = self.meetData[i][-1]
                self.meetData[i][-1] = check[0:-1]
    
        #menu
        self.num = 0
        editMenu = Menu(self.myMenu)
        editMenu.add_command(label = "Add Meet", command = self.addMeet)
        editMenu.add_command(label = "Delete Current Meet", command = self.deleteMeet)
        self.myMenu.add_cascade(label = "Edit", menu=editMenu)
        
        #create and pack all widgets
        self.date = dt.date.today()
        self.backButt = PhotoImage(file = "back.gif")
        self.back_icon = Button(frame11, image = self.backButt, command=self.adminNoPass, cursor="hand2")
        self.back_icon.pack(side=LEFT, padx=10, pady=(20, 0))
    
        #format datetime to output
        self.title_lb = Label(frame11, text=f"Date: {self.date:%A, %B %d, %Y}", font=("Designer", 35), bg="#f0554d")
        self.title_lb.pack(pady=(40, 0))
        
        self.link = Label(frame12, text="Track Database Website", fg="blue", cursor="hand2", font="Arial 15 underline", bg="#f0554d")
        self.link.pack(padx=10)
        #opens link on click
        self.link.bind("<Button-1>", lambda e: webbrowser.open_new_tab("https://www.trackdatabase.com/index.php?year=2024"))

        #arrows to swipe throguh meets
        self.leftArrowImage = PhotoImage(file = "leftArrow.gif")
        self.leftArrow = Button(frame21, image = self.leftArrowImage, command=self.prevMeet, cursor="hand2", bg="white")
        
        self.rightArrowImage = PhotoImage(file = "rightArrow.gif")
        self.rightArrow = Button(frame23, image = self.rightArrowImage, command=self.nextMeet, cursor="hand2", bg="white")
        
        #empty for now
        self.daysLeft_lb = Label(frame22, text="", font=("Genova", 40), bg="white")
        self.daysLeft_lb.pack(pady=(240, 0))
        self.meet_lb = Label(frame22, text="", font=("Genova", 35, "bold"), bg="white")
        self.meet_lb.pack(pady=10)
        self.date_lb = Label(frame22, text="", font=("Genova", 25), bg="white")
        self.date_lb.pack(pady=10)
        
        temp = {} #dictionary just to sort dates easier
        for i in self.meetData:
            #date format
            temp[dt.date(int(i[0].split()[2]), int(i[0].split()[0]), int(i[0].split()[1]))] = i[1]
                
        #DICTIONARY
        self.meetDict = dict(sorted(temp.items()))
        
        #add back to list and reassign reordered meetData
        temp = []
        for k, v in self.meetDict.items():
            temp.append([k, v])
        self.meetData = temp
        
        #if no upcoming meets
        if (len(self.meetData) == 0):
            self.changeScreen()

        else:
            self.leftArrow.pack(side=LEFT, padx=20)
            self.rightArrow.pack(side=RIGHT, padx=20)
            
            if (self.meetData[self.num][0] < self.date): #comapre dates for which is later so if now date is greater then the date is passed
                self.daysLeft_lb.config(text="FINISHED!!")
                self.daysLeft_lb.config(fg="grey")
            else:
                self.daysLeft_lb.config(fg="black")
                #calculate days left between now and a meet by subtracing 2 date times
                self.daysLeft_lb.config(text=f"{(self.meetData[self.num][0]-self.date).days} Days Until Meet")
            #udpate other stuff
            self.meet_lb.config(text=self.meetData[self.num][1])
            self.date_lb.config(text=f"{self.meetData[self.num][0]:%A, %B %d, %Y}")
    
    # addMeet(self)
    # @param: self
    # @return: none
    # This function is triggered by menu bar and prompots user quesitons to add a meet
    def addMeet(self):
        #user inputs by message boxes
        self.meetName = simpledialog.askstring("Input", "What meet is it?", parent=self.win)
        self.year = simpledialog.askinteger("Input", "What year is the meet?", parent=self.win, minvalue=1996, maxvalue=self.date.year+1)

        self.month = simpledialog.askinteger("Input", "What number month?", parent=self.win, minvalue=1, maxvalue=12)
        self.day = simpledialog.askinteger("Input", "What day is it on?", parent=self.win, minvalue=1, maxvalue=31)
        try: #make sure date can be created
            meetDay = dt.date(self.year, self.month, self.day)
            self.meetData.append([meetDay, self.meetName])
            self.num = len(self.meetData)-1 #to show the meet you just created
            self.changeScreen() #update screen
            
            #write to file and update
            writer = open(f"meets.txt", "w")
            writer.write("Date    Meet\n")
            for i in self.meetData:
                writer.write(f"{i[0].month} {i[0].day} {i[0].year}\t{i[1]}")
                if (i != self.meetData[-1]):
                    writer.write("\n")
            writer.close()
        except:
            showErrorBox = messagebox.showerror(message = "Invalid date!")
    
    # deleteMeet(self)
    # @param: self
    # @return: none
    # This function deletes the meet it is showing
    def deleteMeet(self):
        if (len(self.meetData) == 0): #nothing to delete
            return
        self.meetData.pop(self.num) #pop requries index in list
        self.num = max(self.num-1, 0)

        self.changeScreen() #update screen
        
        #writer updates file
        writer = open(f"meets.txt", "w")
        writer.write("Date    Meet\n")
        for i in self.meetData:
            writer.write(f"{i[0].month} {i[0].day} {i[0].year}\t{i[1]}")
            if (i != self.meetData[-1]):
                writer.write("\n")
        writer.close()
    
    # prevMeet(self)
    # @param: self
    # @return: none
    # This function is triggered by the arrow and displays the previosu meet
    def prevMeet(self):
        if (self.num == 0):
            self.num = len(self.meetData)-1
        else:
            self.num -= 1

        self.changeScreen()
        
    # nextMeet(self)
    # @param: self
    # @return: none
    # This function is triggered by the arrow and displays the next meet
    def nextMeet(self):
        if (self.num == len(self.meetData)-1):
            self.num = 0
        else:
            self.num += 1
        self.changeScreen()
        
    # changeScreen(self)
    # @param: self
    # @return: none
    # This function updates the screen with the meet you want to shows information
    def changeScreen(self):
        if (len(self.meetData) == 0): #last meet was deleted
            self.daysLeft_lb.config(text="No upcoming meets!", fg="black")
            self.meet_lb.config(text="")
            self.date_lb.config(text="")
            self.leftArrow.pack_forget()
            self.rightArrow.pack_forget()
            return
        self.leftArrow.pack(side=LEFT, padx=20)
        self.rightArrow.pack(side=RIGHT, padx=20)
        if (self.meetData[self.num][0] < self.date):
            self.daysLeft_lb.config(text="FINISHED!!")
            self.daysLeft_lb.config(fg="grey") #if passed the etxt should be grey
        else:
            self.daysLeft_lb.config(fg="black")
            self.daysLeft_lb.config(text=f"{(self.meetData[self.num][0]-self.date).days} Days Until Meet")
        self.meet_lb.config(text=self.meetData[self.num][1])
        self.date_lb.config(text=f"{self.meetData[self.num][0]:%A, %B %d, %Y}")

#call login screen at first
if __name__ == "__main__":
    window = Tk()
    s1 = Login(window, "Login", 500, 300, 0, 0)
    window.mainloop()
