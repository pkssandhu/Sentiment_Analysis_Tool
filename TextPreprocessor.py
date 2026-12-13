import pandas as pd
import UnicodeDictionary
from UnicodeDictionary import *
import re

def convert(s):
    for unicode, emo in emoji_dict.items():
        s = s.replace(unicode, emo)
    return(s)

def cleaning_URLs(data):
    return re.sub('((www.[^s]+)|(https?://[^s]+))','',data)

def parseClean(s,arr):
    start = 0
    for start in range(0,len(arr),1):
        if(isTag(arr[start][0])):
           arr[start] = "";
        else:
            break

    end = limit = len(arr) - 1;
    for end in range(limit, 0, -1):
        if(len(arr[end]) > 0 and isTag(arr[end][0])):
           arr[end] = "";
        else:
            break
    return getSentence(arr, start, end)

def isTag(string):
    specialChar = "@#"    
    if string in specialChar:
        return True;
    
def remove_unwanted(data):
    return data.replace('@','').replace('#','')

def getSentence(arr, start , end):
    result = "";
    for x in range(start, end + 1):
        if(arr[x] != ""):
            result += arr[x] + " "
    if (result == ""):
        return "NA"
    return result[:-1]

def preprocess(st):
    string=st.strip()

    df=pd.DataFrame({"text":[string]})
    #print(df)
    normalized_tweets = []
    for index, row in df.iterrows():
        s = row["text"]
        s = s.replace('<U+0085>','').replace('<U+2009>','').replace('<U+2069>','').replace('<U+0027>','\'').replace('<U+0091>','\'').replace('<U+0092>','\'').replace('<U+0093>','\"').replace('U+0094','\"').replace('<U+0095>','').replace('<U+0096>','').replace('<U+0097>','').replace('<U+00A0>','').replace('<U+2060>','').replace('<U+2066>','').replace('<', '').replace('>', '').replace('U+','\\u').replace('â\x80\x99', "'").replace('â\x80\xa9', 'e').replace('â\x80\x91', '-').replace('â\x80\x92', '-').replace('â\x80\x93', '-').replace('â\x80\x94', '-').replace('â\x80\x94', '-').replace('â\x80\x98', "'").replace('â\x80\x9b', "'").replace('â\x80\x9c', '"').replace('â\x80\x9c', '"').replace('â\x80\x9d', '"').replace('â\x80\x9e', '"').replace('â\x80\x9f', '"').replace('â\x80\xa6', '...').replace('â\x80\xb2', "'").replace('â\x80\xb3', "'").replace('â\x80\xb4', "'").replace('â\x80\xb5', "'").replace('â\x80\xb6', "'").replace('â\x80\xb7', "'").replace('â\x80\xba', "+").replace('â\x80\xbb', "-").replace('â\x80\xbc', "=").replace('â\x80\xbd', "(").replace('â\x80\xbe', ")").replace('Â¡','').replace('Â¡?','')
        byte_form = s.encode('utf-8')
        decoded_value = byte_form.decode('unicode_escape', errors = 'ignore')
        normalized_tweets.append((decoded_value))
    my_tweets = pd.DataFrame(normalized_tweets)
    my_tweets
    df['normalized_tweets'] = my_tweets[0]
    df[:5]
    df['normalized_tweets'] = df['normalized_tweets'].replace(r'\s+|\\n', ' ', regex=True)
    df['normalized_tweets'] = df['normalized_tweets'].replace(r'\s+|\\r', ' ', regex=True)
    processing_emojis = []
    for index, row in df.iterrows():
        s = row["normalized_tweets"]
        c = convert(s)
        processing_emojis.append((c))
    my_tweets = pd.DataFrame(processing_emojis)
    my_tweets
    df['normalized_tweets2'] = my_tweets[0]
    df[:5]
    a = df['normalized_tweets2'].to_list()
    df['normalized_tweets2'] = df['normalized_tweets2'].apply(lambda x: cleaning_URLs(x))
    a = df['normalized_tweets2'].to_list()
    specialChar = "@#"
    cleaned_tweets1 = []
    for i in df['normalized_tweets2']:
        i = i.lstrip('#')
        arr = i.split()
        result = parseClean(i,arr)
        cleaned_tweets1.append((result))
    my_tweets = pd.DataFrame(cleaned_tweets1)
    my_tweets
    df['cleaned_tweets'] = my_tweets[0]
    a = df['cleaned_tweets'].to_list()
    df['cleaned_tweets'] = df['cleaned_tweets'].apply(lambda x: remove_unwanted(x))
    a = df['cleaned_tweets'].to_list()

    return a[0]
