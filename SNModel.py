from nltk.corpus import sentiwordnet as swn
from nltk import word_tokenize, pos_tag
import nltk
#nltk.download('averaged_perceptron_tagger')
#nltk.download('sentiwordnet')
#nltk.download('wordnet')

def Score(word):
    synsets = list(swn.senti_synsets(word))
    if not synsets:
        return 0
    score = sum([synset.pos_score() - synset.neg_score() for synset in synsets]) / len(synsets)
    return score

def SNAnalysis(Records):
    Positive=0
    Negative=0
    Neutral=0
    for record in Records:
        words = word_tokenize(record)

        total_score = 0
        for word in words:
            score = Score(word)
            total_score += score
        average_score = total_score / len(words)
        
        if abs(average_score) < 0.01:
            Neutral += 1
        elif average_score > 0.01:
            Positive += 1
        else:
            Negative += 1

    return [Positive, Neutral, Negative]
def SNCombinedAnalysis(Records):
    Result=[]
    for record in Records:
        words = word_tokenize(record)

        total_score = 0
        for word in words:
            score = Score(word)
            total_score += score
        average_score = total_score / len(words)
        
        if abs(average_score) < 0.01:
            Result.append(0)
        elif average_score > 0.01:
            Result.append(1)
        else:
            Result.append(-1)

    return Result
#print(SNCombinedAnalysis(['today is bad',"bad"]))
