import praw
import pandas as pd
import os

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.environ.get("_MEIPASS2",os.path.abspath("."))

    return os.path.join(base_path, relative_path)

def ExtractRecords(topic, lim):
    Authentication = praw.Reddit(
        client_id = "",
        client_secret="",
        user_agent = "",
        username= "",
        password = "",
    )

    RecordsList=[]
    
    try:
        Records = Authentication.subreddit('all').search(topic, limit=int(lim)) 

        for record in Records:
            try:
                url = record.url.encode('utf-8', 'ignore').decode('utf-8', 'ignore')
                text = record.title.encode('utf-8', 'ignore').decode('utf-8', 'ignore')
                score = record.score
                #print(url, text, score)
                RecordsList.append({'URL': url, 'Text':text, 'Upvotes':score})
            except UnicodeDecodeError as e:
                return 0
            
    except Exception as e:
        #print(e)
        return 0
    
    df = pd.DataFrame(RecordsList)

    Headers = ['URL', 'Text', 'Upvotes']

    Folder = "DataFiles"
    if not os.path.exists(Folder):
        os.makedirs(Folder)
        
    FilePath = resource_path(Folder+'/'+topic+'.xlsx')
    df.to_excel(FilePath, index=False, header=Headers)
    
    return len(RecordsList)
        