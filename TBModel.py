from textblob import TextBlob
from nltk import tokenize
import math

def TBAnalysis(Records):
    Positive=0
    Negative=0
    Neutral=0
    for record in Records:

        sentence_list = tokenize.sent_tokenize(record)
        
        tweet_polarity = 0.0

        for sentence in sentence_list:
            polr = TextBlob(sentence).sentiment.polarity
            tweet_polarity += polr

        sentiment_polarity=round((tweet_polarity/len(sentence_list)), 4)

        if sentiment_polarity > 0.05:
            Positive += 1
        elif sentiment_polarity < -0.05:
            Negative += 1
        else:
            Neutral += 1
    return [Positive, Neutral, Negative]

def TBCombinedAnalysis(Records):
    Result=[]
    for record in Records:

        sentence_list = tokenize.sent_tokenize(record)
        
        tweet_polarity = 0.0

        for sentence in sentence_list:
            polr = TextBlob(sentence).sentiment.polarity
            tweet_polarity += polr

        sentiment_polarity=round((tweet_polarity/len(sentence_list)), 4)

        if sentiment_polarity > 0.05:
            Result.append(1)
        elif sentiment_polarity < -0.05:
            Result.append(-1)
        else:
            Result.append(0)
    return Result
#print(TBCombinedAnalysis(["good","bad","monday"]))
