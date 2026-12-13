import pandas as pd
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import warnings
from sklearn.exceptions import DataConversionWarning

    
def CreateModel(DataSet):
    
    train_data, test_data, train_labels, test_labels = train_test_split(DataSet['Text'], DataSet['Label'],test_size=0.2, random_state=42)
    global vectorizer
    vectorizer = TfidfVectorizer(max_features=5000)
    train_features = vectorizer.fit_transform(train_data)
    test_features = vectorizer.transform(test_data)
    warnings.filterwarnings("ignore", category=UserWarning)

    lr_model = LogisticRegression(max_iter=1000)

    param_grid = {'C': [0.001, 0.01, 0.1, 1, 10, 100]}
    grid_search = GridSearchCV(lr_model, param_grid, scoring='accuracy', cv=5)
    grid_search.fit(train_features, train_labels)

    best_params = grid_search.best_params_
    LGR = grid_search.best_estimator_
    warnings.resetwarnings()

    return LGR

def LGRAnalysis(DataSet, Records):
    LGRModel = CreateModel(DataSet)
    TransformedData = vectorizer.transform(Records)
    Predictions = LGRModel.predict(TransformedData)
    Positive=0
    Negative=0
    Neutral=0
    #i=0
    for prediction in Predictions:
        #print(Records[i],prediction)
        #i+= 1
        if prediction == 1:
            Positive += 1
        elif prediction == -1:
            Negative += 1
        else:
            Neutral += 1
    return [Positive, Neutral, Negative]

def LGRCombinedAnalysis(DataSet, Records):
    LGRModel = CreateModel(DataSet)
    TransformedData = vectorizer.transform(Records)
    Predictions = LGRModel.predict(TransformedData)
    Result=[]
    #i=0
    for prediction in Predictions:
        #print(Records[i],prediction)
        #i+= 1
        if prediction == 1:
            Result.append(1)
        elif prediction == -1:
            Result.append(-1)
        else:
            Result.append(0)
    return Result

#file_path="output.xlsx"
#df = pd.read_excel(file_path)
#print(df)
#print(LGRCombinedAnalysis(df, df['Text']))

