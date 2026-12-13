import tkinter as tk
from tkinter import ttk
from tkinter import *
#import threading
import tkinter.messagebox
import time
from tkinter import filedialog
import openpyxl,xlrd
from openpyxl import Workbook
import cv2
import numpy as np
import numpy
import pandas as pd
import os
import Main
import ExtractionAPI

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.environ.get("_MEIPASS2",os.path.abspath("."))

    return os.path.join(base_path, relative_path)

def create_popup():
    global popup
    popup = Toplevel(ExtWizard)
    popup.title("Please Wait !")

    popup.overrideredirect(1)

    label = Label(popup, text="   Loading ...   ")
    label.pack(padx=20, pady=20)

def ExitToMenu():
    ExtWizard.destroy()
    Main.SelectionWizard()
def Extract():
    topic = str(Topic.get()).strip()
    limit = str(Limit.get()).strip()


    if topic == "" or limit == "" or (not limit.isnumeric()):
        tkinter.messagebox.showinfo("Error !!",  "Invalid Parameters !!!") 
    else:
        #LoadProgressBar()
        #thread = threading.Thread(target=ExtractionAPI.ExtractRecords(topic, limit))
        #thread.start()
        #create_popup()
        result = ExtractionAPI.ExtractRecords(topic, limit)
        #print(result)
        #popup.destroy()
        if result==0:
            tkinter.messagebox.showinfo("Error !!",  "Unable to Retrieve Records !!!.\n\nPlease Check Your Connection \nor Try after Some Time.") 
        else:
            Label2= Label(ExtWizard, text= str("RECORDS EXTRACTED: "+str(result)+".  File Saved Successfully."), font=('Times New Roman bold',13), bg="#3b8132", fg="white")
            Label2.grid(row=6,column=1,columnspan=2, padx=12, pady=7)
            ExitBtn = tk.Button(ExtWizard, text ="Exit To Menu",justify=CENTER,width=20,height=3,bg="#D3D3D3", command = ExitToMenu)    
            ExitBtn.grid(row=7,column=1,columnspan=2,pady=10)
        
def ExtractionWizard():
    global ExtWizard
    global Topic
    global Limit
    global Progress
    global ProgressBar
    ExtWizard = Tk()
    Topic = StringVar()
    Limit = StringVar()
    Progress = DoubleVar()
    #ProgressBar = ttk.Progressbar(ExtWizard, variable=Progress, maximum=100)
    #ProgressBar.grid(row=5,column=1,columnspan=2)
    
    ExtWizard.iconphoto(True, PhotoImage(file = resource_path("logo.png")))
    ExtWizard.title("Twitter Data Classification Tool")
    
    ExtWizard.eval('tk::PlaceWindow . center')
    ExtWizard.resizable(False, False)
     
    Label1= Label(ExtWizard, text= "Twitter Data Classification Tool", font=('Times New Roman bold',20))
    Label1.grid(row=1,column=1,columnspan=2,pady=15,padx=20)

    Label2= Label(ExtWizard, text= "Extraction Wizard", font=('Times New Roman bold',17))
    Label2.grid(row=2,column=1,columnspan=2)

    Label2= Label(ExtWizard, text= "Analysis Topic:", font=('Times New Roman bold',13))
    Label2.grid(row=3,column=1,padx=20,pady=(15,5),sticky=W)

    TopicEntry=Entry(ExtWizard,font=('Times New Roman',15),textvariable=Topic,width=20)
    TopicEntry.grid(row=3,column=2,padx=20,pady=(10,5),sticky=W)

    Label3= Label(ExtWizard, text= "Max. Records Limit:", font=('Times New Roman bold',13))
    Label3.grid(row=4,column=1,padx=20,pady=(5,5),sticky=W)

    LimitEntry=Entry(ExtWizard,font=('Times New Roman',15),textvariable=Limit,width=20)
    LimitEntry.grid(row=4,column=2,padx=20,pady=(10,5),sticky=W)            

    ExtractBtn = tk.Button(ExtWizard, text ="Extract and Save Records",justify=CENTER,bg="#D3D3D3",width=20,height=3, command = Extract)    
    ExtractBtn.grid(row=5,column=1,columnspan=2,pady=15)

    ExtWizard.mainloop()
    
#ExtractionWizard()
