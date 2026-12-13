import nltk
from nltk.sentiment import SentimentIntensityAnalyzer
from nltk import tokenize
import math


analyzer = SentimentIntensityAnalyzer()
def NLTKAnalysis(Records):
    Positive=0
    Negative=0
    Neutral=0
    for record in Records:

        sentence_list = tokenize.sent_tokenize(record)
        
        tweet_polarity = 0.0

        for sentence in sentence_list:
            polarity_list = analyzer.polarity_scores(sentence)
            tweet_polarity += polarity_list["compound"]

        sentiment_polarity=round((tweet_polarity/len(sentence_list)), 4)

        if sentiment_polarity > 0.05:
            Positive += 1
        elif sentiment_polarity < -0.05:
            Negative += 1
        else:
            Neutral += 1
    return [Positive, Neutral, Negative]

def NLTKCombinedAnalysis(Records):
    Result=[]
    for record in Records:

        sentence_list = tokenize.sent_tokenize(record)
        
        tweet_polarity = 0.0

        for sentence in sentence_list:
            polarity_list = analyzer.polarity_scores(sentence)
            tweet_polarity += polarity_list["compound"]

        sentiment_polarity=round((tweet_polarity/len(sentence_list)), 4)

        if sentiment_polarity > 0.05:
            Result.append(1)
        elif sentiment_polarity < -0.05:
            Result.append(-1)
        else:
            Result.append(0)
    return Result
#print(NLTKCombinedAnalysis(["good","bad","monday"]))
