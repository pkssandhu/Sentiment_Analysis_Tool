import tkinter as tk
from tkinter import ttk
from tkinter import *
from tkinter import filedialog
import tkinter.messagebox
import openpyxl,xlrd
from openpyxl import Workbook
import cv2
import TextPreprocessor
import numpy as np
import numpy
import pandas as pd
import os
import VaderModel
import NLTKModel
import AFINNModel
import TBModel
import SNModel
import SVMModel
import NBModel
import LGRModel
import RFModel
import KNNModel
import TrainingDataSetGenerator
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.environ.get("_MEIPASS2",os.path.abspath("."))

    return os.path.join(base_path, relative_path)

def ExtractFileName(path):
    fname=path[::-1]
    pos=(str(fname)).find("/")
    fname=fname[0:pos][:4:-1]#+"_"+fname[0:pos][3::-1]
    return fname

"""
def SingleModelGraph(Result, ModelName):
    fig = Figure(figsize=(6, 4), dpi=100)
    ax = fig.add_subplot(111)
    
    canvas = FigureCanvasTkAgg(fig, master=Frame4)
    canvas_widget = canvas.get_tk_widget()
    canvas_widget.grid(row=0, column=0)
    data = {'Positive':Result[0], 'Neutral':Result[1], 'Negative':Result[2]}
    sentiment = list(data.keys())
    no_of_records = list(data.values())
    ax.clear()
    ax.barh(sentiment, no_of_records, width = 0.4)
    y=[Result[0],Result[1],Result[2]]
    for i in range(len(y)):
        ax.text(i,y[i],y[i])

    canvas.draw()

""" 

def SingleModelGraph(Result, ModelName):
    for widget in Frame4.winfo_children():
        widget.destroy()
    canvas = tk.Canvas(Frame4, width=Frame4.winfo_width(), height=Frame4.winfo_height())
    canvas.pack()
    width=Frame4.winfo_width()
    height=Frame4.winfo_height()

    max_value = max(Result)
    colors = ["lightgreen", "lightblue", "lightcoral"]
    categories = ["Positive", "Neutral", "Negative"]
    canvas.delete("bars")

    canvas.create_text(int(width*0.5), int(height/16), text=ModelName+"\n\nSentiment Analysis", font=("Arial", 18, "bold"),anchor="center", justify="center")
    
    canvas.create_text(35 , int(height/5)-35, text='( '+str(TopicName)+' )', font=("Arial", 14, "bold"), anchor="w")
    
    for i, value in enumerate(Result):
        x0 = 120
        x1 = x0 + (value / max_value) * (0.75*width)
        y0 = i * int(height/6) + int(height/5)
        y1 = y0 + int(height/8)

        canvas.create_rectangle(x0, y0, x1, y1, fill=colors[i], tags="bars")
        canvas.create_text(x1 + 30, y0 + 45, text=str(value),font=("Arial",13,"bold"), tags="bars")
        canvas.create_text(60, y0 + 45, text=categories[i],font=("Arial",13,"bold"), tags="bars")

    PosPerc = int((Result[0] / sum(Result))*100)
    NeuPerc = int((Result[1] / sum(Result))*100)
    NegPerc = 100-(PosPerc+NeuPerc)

    if(PosPerc>=NegPerc and PosPerc>=NeuPerc):
        overall="POSITIVE"
    elif(NegPerc>=PosPerc and NegPerc>=NeuPerc):
        overall="NEGATIVE"
    elif(NeuPerc>=PosPerc and NeuPerc>=NegPerc):
        overall="NEUTRAL"
        
    canvas.create_text(int(width*0.2), int(height*0.75), text=str("Positive: "+str(PosPerc)+"%"),font=("Arial",15,"bold"), tags="bars")
    canvas.create_text(int(width*0.5), int(height*0.75), text=str("Neutral: "+str(NeuPerc)+"%"),font=("Arial",15,"bold"), tags="bars")
    canvas.create_text(int(width*0.8), int(height*0.75), text=str("Negative: "+str(NegPerc)+"%"),font=("Arial",15,"bold"), tags="bars")
    canvas.create_text(int(width*0.5), int(height*0.85), text=str("Overall Result: "+overall),font=("Arial",18,"bold"), tags="bars")
    canvas.create_text(int(width*0.5), int(height*0.90), text=str("(Total Records Analyzed: "+str(len(Records))+')'),font=("Arial",13,"bold"), tags="bars")

def MultiModelGraph(Result, ModelsName):
    for widget in Frame4.winfo_children():
        widget.destroy()
    canvas = tk.Canvas(Frame4, width=Frame4.winfo_width(), height=Frame4.winfo_height())
    canvas.pack()
    width=Frame4.winfo_width()
    height=Frame4.winfo_height()

    max_value = max(Result)
    colors = ["lightgreen", "lightblue", "lightcoral"]
    categories = ["Positive", "Neutral", "Negative"]
    canvas.delete("bars")

    ModelsNameString=', '.join(ModelsName)
    
    canvas.create_text(int(width*0.5), int(height/13), text=ModelsNameString+str("\n\nCombined Sentiment Analysis"), font=("Arial", 17, "bold"),width= int(width - 20),anchor="center", justify="center")
    canvas.create_text(35 , int(height/5)-35, text='( '+str(TopicName)+' )', font=("Arial", 14, "bold"), anchor="w")

    for i, value in enumerate(Result):
        x0 = 120
        x1 = x0 + (value / max_value) * (0.75*width)
        y0 = i * int(height/6) + int(height/5)
        y1 = y0 + int(height/8)

        canvas.create_rectangle(x0, y0, x1, y1, fill=colors[i], tags="bars")
        canvas.create_text(x1 + 30, y0 + 45, text=str(value),font=("Arial",13,"bold"), tags="bars")
        canvas.create_text(60, y0 + 45, text=categories[i],font=("Arial",13,"bold"), tags="bars")

    PosPerc = int((Result[0] / sum(Result))*100)
    NeuPerc = int((Result[1] / sum(Result))*100)
    NegPerc = 100-(PosPerc+NeuPerc)

    if(PosPerc>=NegPerc and PosPerc>=NeuPerc):
        overall="POSITIVE"
    elif(NegPerc>=PosPerc and NegPerc>=NeuPerc):
        overall="NEGATIVE"
    elif(NeuPerc>=PosPerc and NeuPerc>=NegPerc):
        overall="NEUTRAL"
        
    canvas.create_text(int(width*0.2), int(height*0.75), text=str("Combined Positive: "+str(PosPerc)+"%"),font=("Arial",15,"bold"), tags="bars")
    canvas.create_text(int(width*0.5), int(height*0.75), text=str("Combined Neutral: "+str(NeuPerc)+"%"),font=("Arial",15,"bold"), tags="bars")
    canvas.create_text(int(width*0.8), int(height*0.75), text=str("Combined Negative: "+str(NegPerc)+"%"),font=("Arial",15,"bold"), tags="bars")
    canvas.create_text(int(width*0.5), int(height*0.85), text=str("Overall Combined Result: "+overall),font=("Arial",18,"bold"), tags="bars")
    canvas.create_text(int(width*0.5), int(height*0.90), text=str("(Total Records Analyzed: "+str(len(Records))+')'),font=("Arial",13,"bold"), tags="bars")

    
def Display():
    #print(SVM.get(), NB.get(), LGR.get(), KNN.get(), RF.get())
    counts = [SVM.get(), NB.get(), LGR.get(), KNN.get(), RF.get(), Vader.get(), NLTK.get(), AFINN.get(), SN.get(), TB.get()]
    count = counts.count(1)
    ModelDict = {0:'SVM', 1:'NB', 2:'LGR', 3:'KNN', 4:'RF', 5:'Vader', 6:'SN', 7:'AFINN', 8:'NLTK', 9:'TB'}

    SVM.set(0)
    NB.set(0)
    LGR.set(0)
    KNN.set(0)
    RF.set(0)
    Vader.set(0)
    NLTK.set(0)
    AFINN.set(0)
    SN.set(0)
    TB.set(0)
    
    ModelName = {0:'SVM Model', 1:'Naive Bayes Model', 2:'Logistic Regression Model', 3:'KNN Model', 4:'Random Forest Model', 5:'Vader Lexicon Model', 6:'NLTK Lexicon Model', 7:'AFINN Lexicon Model', 8:'SentiWordNet Lexicon Model', 9:'TextBlob Lexicon Model'}

    if count == 0:
        tkinter.messagebox.showinfo("Error !!",  "Please Make a Valid Selection !!!")
    else:
        Label6.destroy()
        if count == 1:
            index = counts.index(1)
            ModelFile=ModelDict[index]+'Model'
            #print(str(str(ModelFile)+'.'+ModelDict[index]+'Analysis(Records)'))
            if index<=4:
                Result = eval(str(ModelFile)+'.'+ModelDict[index]+'Analysis(TrainingDataSet,Records)')
            else:
                Result = eval(str(ModelFile)+'.'+ModelDict[index]+'Analysis(Records)')
            SingleModelGraph(Result, ModelName[index])
        else:
            Models=[]
            ResultList=[0]*10
            for i in range(len(counts)):
                if counts[i]==1:
                    Models.append(i)
                    ModelFile=ModelDict[i]+'Model'
                    if i<=4:
                        ResultList[i] = eval(str(ModelFile)+'.'+ModelDict[i]+'CombinedAnalysis(TrainingDataSet,Records)')
                    else:
                        ResultList[i] = eval(str(ModelFile)+'.'+ModelDict[i]+'CombinedAnalysis(Records)')
                    
            CombinedPositive = 0
            CombinedNegative = 0
            CombinedNeutral = 0

            for RecIndex in range(len(Records)):
                ModelResults=[]
                for ModelIndex in Models:
                    ModelResults.append(ResultList[ModelIndex][RecIndex])
                if len(set(ModelResults))==1:
                    if ModelResults[0]==1:
                        CombinedPositive += 1
                        
                    elif ModelResults[0]==-1:
                        CombinedNegative += 1
                        
                    elif ModelResults[0]==0:
                        CombinedNeutral += 1
                        
            CombinedResult=[CombinedPositive, CombinedNeutral, CombinedNegative]
            
            ModelNameList=[]
            #print(CombinedResult)
            for i in Models:
                ModelNameList.append(ModelName[i])
            #print(ModelNameList)
            MultiModelGraph(CombinedResult, ModelNameList)
            
            """
            for record in Records:
                Pos=[]
                Neg=[]
                Neu=[]
                for index in Models:
                    ModelFile=ModelDict[index]+'Model'
                    if index<=4:
                        Result = eval(str(ModelFile)+'.'+ModelDict[index]+'Analysis(TrainingDataSet,[record])')
                    else:
                        Result = eval(str(ModelFile)+'.'+ModelDict[index]+'Analysis([record])')
                    if Result[0]==1:
                        Pos.append(1)
                        Neg.append(0)
                        Neu.append(0)
                    elif Result[1]==1:
                        Pos.append(0)
                        Neg.append(0)
                        Neu.append(1)
                    else:
                        Pos.append(0)
                        Neg.append(1)
                        Neu.append(0)
                PosCheck=0
                NegCheck=0
                NeuCheck=0
                for i in Pos:
                    if i == 0:
                        PosCheck=1
                for i in Neg:
                    if i == 0:
                        NegCheck=1
                for i in Neu:
                    if i == 0:
                        NeuCheck=1
                #print(Pos)
                #print(Neg)
                #print(Neu)
                if PosCheck==0:
                    #print("Positive")
                    CombinedPositive += 1
                elif NegCheck==0:
                    #print("Negative")
                    CombinedNegative += 1
                elif NeuCheck==0:
                    #print("Neutral")
                    CombinedNeutral += 1
            """

def AnalysisWizard(Path):
    
    global TopicName
    global SVM
    global NB
    global LGR
    global KNN
    global RF
    
    global Vader
    global NLTK
    global AFINN
    global SN
    global TB
    
    global Label6
    global Records
    global TrainingDataSet
    TopicName = ExtractFileName(Path)
    data = pd.read_excel(Path) 
    Records = data['Text'].tolist()

    TrainingDataSet = TrainingDataSetGenerator.GetTrainDataSet(Records)
    #print(len(TrainingDataSet))
    #print((TrainingDataSet))
    for i in range(len(Records)):
        Records[i]=TextPreprocessor.preprocess(Records[i])
    #print(type(Records))
    #print(df)

    
    AnalysisWin = Tk()
    AnalysisWin.title("Twitter Data Classification Tool")
    AnalysisWin.iconphoto(True, PhotoImage(file = resource_path("logo.png")))
    ScreenWidth = AnalysisWin.winfo_screenwidth()
    ScreenHeight = AnalysisWin.winfo_screenheight()
    geom=str(ScreenWidth)+'x'+str(ScreenHeight)
    AnalysisWin.geometry(geom)
    AnalysisWin.state('zoomed')
    Frame1=LabelFrame(AnalysisWin,highlightthickness=0)
    Frame1.pack(fill="both", expand="yes")
    Label1 = Label(Frame1,text="TWITTER DATA CLASSIFICATION TOOL",font=('Times New Roman bold',18))
    Label1.pack(expand=YES, fill=BOTH)
    
    SVM = IntVar()
    NB = IntVar()
    LGR = IntVar()
    KNN = IntVar()
    RF = IntVar()
        
    Vader = IntVar()
    NLTK = IntVar()
    AFINN = IntVar()
    SN = IntVar()
    TB = IntVar()

    Frame2=LabelFrame(AnalysisWin,text="Analysis Topic",highlightthickness=0,height=int(ScreenHeight*0.09),font=('Times New Roman bold',15))
    Frame2.pack(padx=0, pady=0,fill="both",expand="yes") 
    Frame2.pack_propagate(0)
    
    Label2 = Label(Frame2,text="Analysis Topic: "+TopicName.upper(),font=('Times New Roman bold',19))
    Label2.pack(expand=YES, fill=BOTH)
    
    Frame3=LabelFrame(AnalysisWin,text="Model Selection Pane",width=int(ScreenWidth*0.3),height=int(ScreenHeight*0.8),highlightthickness=0,font=('Times New Roman bold',15))
    Frame3.pack(side=LEFT,fill="both", expand="yes")
    Frame3.pack_propagate(0)
    
    Label3 = Label(Frame3,text="(Check Multiple Models for Combined Analysis)",font=('Times New Roman bold',14))
    Label3.grid(row=1,column=1, padx=40, pady=(10,5), sticky=NS)
    
    
    Label4 = Label(Frame3,text="◘ Machine Learning Models",font=('Times New Roman bold',17))
    Label4.grid(row=2,column=1,columnspan=2,sticky=W, padx=20, pady=(5,10))

    
    SVM_Btn = Checkbutton(Frame3,text='SVM Model',variable=SVM,onvalue='1',offvalue='0',font=('Times New Roman bold',15))
    SVM_Btn.grid(row=3,column=1,columnspan=2,sticky=W, padx=70, pady=2)

    NB_Btn = Checkbutton(Frame3,text='Naive Bayes Model',variable=NB,onvalue='1',offvalue='0',font=('Times New Roman bold',15))
    NB_Btn.grid(row=4,column=1,columnspan=2,sticky=W, padx=70, pady=2)

    LR_Btn = Checkbutton(Frame3,text='Logistic Regr. Model',variable=LGR,onvalue='1',offvalue='0',font=('Times New Roman bold',15))
    LR_Btn.grid(row=5,column=1,columnspan=2,sticky=W, padx=70, pady=2)

    KNN_Btn = Checkbutton(Frame3,text='KNN Model',variable=KNN,onvalue='1',offvalue='0',font=('Times New Roman bold',15))
    KNN_Btn.grid(row=6,column=1,columnspan=2,sticky=W, padx=70, pady=2)
    
    RF_Btn = Checkbutton(Frame3,text='Random Forest Model',variable=RF,onvalue='1',offvalue='0',font=('Times New Roman bold',15))
    RF_Btn.grid(row=7,column=1,columnspan=2,sticky=W, padx=70, pady=2)


    
    Label5 = Label(Frame3,text="◘ Lexicon Based Models",font=('Times New Roman bold',17))
    Label5.grid(row=8,column=1,columnspan=2,sticky=W, padx=20, pady=(5,5))
    

    Vdr_Btn = Checkbutton(Frame3,text='Vader Analysis',variable=Vader,onvalue='1',offvalue='0',font=('Times New Roman bold',15))
    Vdr_Btn.grid(row=9,column=1,columnspan=2,sticky=W, padx=70, pady=2)
    
    SN_Btn = Checkbutton(Frame3,text='SentiWordNet Lexicon',variable=SN,onvalue='1',offvalue='0',font=('Times New Roman bold',15))
    SN_Btn.grid(row=10,column=1,columnspan=2,sticky=W, padx=70, pady=2)
    

    AFINN_Btn = Checkbutton(Frame3,text='AFINN Lexicon',variable=AFINN,onvalue='1',offvalue='0',font=('Times New Roman bold',15))
    AFINN_Btn.grid(row=11,column=1,columnspan=2,sticky=W, padx=70, pady=2)

    NLTK_Btn = Checkbutton(Frame3,text='NLTK Toolkit',variable=NLTK,onvalue='1',offvalue='0',font=('Times New Roman bold',15))
    NLTK_Btn.grid(row=12,column=1,columnspan=2,sticky=W, padx=70, pady=2)

    TB_Btn = Checkbutton(Frame3,text='TextBlob Model',variable=TB,onvalue='1',offvalue='0',font=('Times New Roman bold',15))
    TB_Btn.grid(row=13,column=1,columnspan=2,sticky=W, padx=70, pady=2)

                
    AnalyzeBtn = tk.Button(Frame3, text ="Analyze",justify=CENTER,bg="#D3D3D3",width=20,height=3, command=Display)    
    AnalyzeBtn.grid(row=13,column=1,sticky=E, padx=50)
                 
    global Frame4
    global canvas
    
    Frame4=LabelFrame(AnalysisWin,text="Result Window",width=int(ScreenWidth*0.7),height=int(ScreenHeight*0.8),highlightthickness=0,font=('Times New Roman bold',15))
    Frame4.pack(side=RIGHT,fill="both", expand="yes")
    Frame4.pack_propagate(0)

    canvas = tk.Canvas(Frame4, width=Frame4.winfo_width(), height=Frame4.winfo_height())

    Label6 = Label(Frame4,text="Please Select Analysis Model(s)",font=('Times New Roman bold',17))
    Label6.pack(expand=YES, fill=BOTH)
    
    AnalysisWin.mainloop()
                 
#AnalysisWizard("DataFiles/LPU.xlsx") 
