from afinn import Afinn

afinn = Afinn()
def AFINNAnalysis(Records):
    Positive=0
    Negative=0
    Neutral=0
    for record in Records:
        sentiment_polarity = afinn.score(record)

        if sentiment_polarity > 0:
            Positive += 1
        elif sentiment_polarity < 0:
            Negative += 1
        else:
            Neutral += 1
    return [Positive, Neutral, Negative]

def AFINNCombinedAnalysis(Records):
    Result=[]
    for record in Records:
        sentiment_polarity = afinn.score(record)

        if sentiment_polarity > 0:
            Result.append(1)
        elif sentiment_polarity < 0:
            Result.append(-1)
        else:
            Result.append(0)
    return Result
#print(AFINNCombinedAnalysis(["hello, i am not good"]))
