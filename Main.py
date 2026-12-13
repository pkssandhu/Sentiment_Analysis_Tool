import tkinter as tk
from tkinter import *
import os
import ExtractionGUI
import FileSelectorGUI
import AnalysisGUI

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.environ.get("_MEIPASS2",os.path.abspath("."))

    return os.path.join(base_path, relative_path)
        
def SelectionWizard():
    global SelWizard
    SelWizard = Tk()
    ScreenWidth = SelWizard.winfo_screenwidth()
    ScreenHeight = SelWizard.winfo_screenheight()
    
    SelWidth = int(ScreenWidth/3)
    SelHeight = int(ScreenHeight/3)

    posRight = str(int(ScreenWidth/2-SelWidth/2))
    posDown = str(int(ScreenHeight/2-SelHeight/2))
    geom=str(SelWidth)+'x'+str(SelHeight)+'+'+posRight+'+'+posDown
    
    #SelWizard.geometry(geom)
    #SelWizard.maxsize(SelWidth,SelHeight)
    #SelWizard.minsize(SelWidth,SelHeight)
    SelWizard.resizable(False, False)


    
    SelWizard.iconphoto(True, PhotoImage(file = resource_path("logo.png")))
    SelWizard.title("Twitter Data Classification Tool")
    
    SelWizard.eval('tk::PlaceWindow . center')

     
    Label1= Label(SelWizard, text= "Twitter Data Classification Tool", font=('Times New Roman bold',20))
    Label1.grid(row=1,column=1,columnspan=2,pady=15,padx=20)

    Label2= Label(SelWizard, text= "Selection Wizard", font=('Times New Roman bold',15))
    Label2.grid(row=3,column=1,columnspan=2)
            
    ExtractBtn = tk.Button(SelWizard, text ="Data Extraction",justify=CENTER,bg="#D3D3D3",width=20,height=3, command = LoadExtractionGUI)    
    ExtractBtn.grid(row=4,column=1,padx=(50,20),pady=30)

    AnalyzeBtn = tk.Button(SelWizard, text ="Data Analysis",justify=CENTER,bg="#D3D3D3",width=20,height=3, command = LoadFileSelectorGUI)    
    AnalyzeBtn.grid(row=4,column=2,padx=(20,50),pady=30)

    Label3= Label(SelWizard, text= "Dev. By: P.K. Sandhu", font=('Times New Roman bold',10))
    Label3.grid(row=5,column=2)

    SelWizard.mainloop()

def LoadExtractionGUI():
    SelWizard.destroy()
    ExtractionGUI.ExtractionWizard()
    
def LoadFileSelectorGUI():
    SelWizard.destroy()
    Path = FileSelectorGUI.FileSelectorWizard()
    AnalysisGUI.AnalysisWizard(Path)

if __name__ == "__main__":     
    SelectionWizard()
