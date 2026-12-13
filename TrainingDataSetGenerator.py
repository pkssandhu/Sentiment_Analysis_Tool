import pandas as pd
import VaderModel
import AFINNModel
import TBModel

def GetTrainDataSet(Records):
    #df = pd.DataFrame(columns=['Text', 'Label'])
    Rec = []
    Lbl = []

    for record in Records:
        Vader = VaderModel.VaderAnalysis([record])
        AFINN  = AFINNModel.AFINNAnalysis([record])
        TextBlob = TBModel.TBAnalysis([record])

        label = -2
        for i in range(0,3):
            if Vader[i]==1 and AFINN[i]==1 and TextBlob[i]==1:
                if i==0:
                    label=1
                elif i==1:
                    label=0
                else:
                    label=-1
                break
        if label != -2:
            Rec.append(record)
            Lbl.append(label)
            
    df = pd.DataFrame({'Text': Rec, 'Label': Lbl})
    #df.to_excel('output.xlsx', index=False)
    return df
                    
            
        
