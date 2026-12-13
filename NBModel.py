import pandas as pd
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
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

    nb_model = MultinomialNB()

    param_grid = {'alpha': [0.1,0.5,1,5,10]}
    grid_search = GridSearchCV(nb_model, param_grid, scoring='accuracy', cv=5)
    grid_search.fit(train_features, train_labels)

    best_params = grid_search.best_params_
    NB = grid_search.best_estimator_
    warnings.resetwarnings()

    return NB

def NBAnalysis(DataSet, Records):
    NBModel = CreateModel(DataSet)
    TransformedData = vectorizer.transform(Records)
    Predictions = NBModel.predict(TransformedData)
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

def NBCombinedAnalysis(DataSet, Records):
    NBModel = CreateModel(DataSet)
    TransformedData = vectorizer.transform(Records)
    Predictions = NBModel.predict(TransformedData)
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
#print(NBCombinedAnalysis(df, df['Text']))

