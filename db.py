from pymongo import MongoClient

def get_connection():
    client = MongoClient(
        "mongodb+srv://milanpop00:popjecaR00*@cluster0.dijtdbo.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
    )
    return client["quiz_db"]
