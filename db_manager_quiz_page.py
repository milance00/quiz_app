from db import get_connection
import datetime
from bson import ObjectId

def get_questions(quiz_id):
    db = get_connection()

    pipeline = [
        {"$match": {"quiz_id": ObjectId(quiz_id)}},
        {"$sample": {"size": 20}}
    ]
    cursor = db.questions.aggregate(pipeline)
    questions = list(cursor) 
    return questions



def save_score(player_id, quiz_id, score):
    db = get_connection()

    existing = db.scores.find_one({
        "user_id": ObjectId(player_id),
        "quiz_id": ObjectId(quiz_id)
    })

    now = datetime.datetime.now()

    if existing:
        if score > existing["max_score"]:
            db.scores.update_one(
                {"_id": existing["_id"]},
                {"$set": {"max_score": score, "date": now}}
            )
    else:
        db.scores.insert_one({
            "user_id": ObjectId(player_id),
            "quiz_id": ObjectId(quiz_id),
            "max_score": score,
            "date": now
        })
