import tkinter as tk
from tkinter import ttk
from tkinter import *
from tkinter import filedialog
import openpyxl,xlrd
from openpyxl import Workbook
import cv2
import numpy as np
import numpy
import pandas as pd
import os

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.environ.get("_MEIPASS2",os.path.abspath("."))

    return os.path.join(base_path, relative_path)

Path = ""

def FileSelectorWizard():
    FileSelector = Tk()
    ScreenWidth = FileSelector.winfo_screenwidth()
    ScreenHeight = FileSelector.winfo_screenheight()
    FileSelector.iconphoto(True, PhotoImage(file = resource_path("logo.png")))
    SelWidth = int(ScreenWidth/4)
    SelHeight = int(ScreenHeight/4)

    posRight = str(int(ScreenWidth/2-SelWidth/2))
    posDown = str(int(ScreenHeight/2-SelHeight/2))
    geom=str(SelWidth)+'x'+str(SelHeight)+'+'+posRight+'+'+posDown
    
    def GetFilePath():
        global Path
        file = tk.filedialog.askopenfile(filetypes=[("Excel Files",'.xlsx')])
        if(file):
            Path = str(file.name)
            FileSelector.destroy()    
    FileSelector.title("Data File Selection")
    FileSelector.geometry(geom)
    FileSelector.maxsize(SelWidth,SelHeight)
    FileSelector.minsize(SelWidth,SelHeight)
    FileSelector.resizable(False, False)
    label= Label(FileSelector, text= "Upload Excel File", font=('Times New Roman bold',20))
    label.pack(padx=20, pady=20)
    SelBtn = tk.Button(FileSelector, text ="Select File",justify=CENTER,bg="#D3D3D3",width=20,height=3, command = GetFilePath)    
    SelBtn.pack(padx=20, pady=10)
    FileSelector.mainloop()
    return Path

#print(FileSelectorWizard())
