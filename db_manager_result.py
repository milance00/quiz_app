from db import get_connection
from bson import ObjectId

def fetch_playable_quizzes(limit=0, offset=0):
    db = get_connection()

    pipeline = [
        {
            "$lookup": {
                "from": "questions",
                "localField": "_id",
                "foreignField": "quiz_id",
                "as": "questions"
            }
        },
        {
            "$addFields": {
                "question_count": {"$size": "$questions"}
            }
        },
        {
            "$match": {
                "question_count": {"$gte": 20}
            }
        },
        {
            "$project": {
                "quiz_name": 1,
                "category": 1,
                "question_count": 1
            }
        },
        {"$sort": {"_id": -1}},
        {"$skip": offset}
    ]

    if limit > 0:
        pipeline.append({"$limit": limit})

    return list(db.quizzes.aggregate(pipeline))

def fetch_number_of_playable_quizzes():
    db = get_connection()
    return db.quizzes.count_documents({"question_count": {"$gte": 20}})


def fetch_top_scores(quiz_id, limit):
    db = get_connection()

    pipeline = [
        {"$match": {"quiz_id": ObjectId(quiz_id)}},

        {"$sort": {"max_score": -1, "date": -1}},

        {
            "$group": {
                "_id": "$user_id",
                "max_score": {"$first": "$max_score"},
                "date": {"$first": "$date"},
                "quiz_id": {"$first": "$quiz_id"}
            }
        },

        {
            "$lookup": {
                "from": "users",
                "localField": "_id",
                "foreignField": "_id",
                "as": "user"
            }
        },
        {"$unwind": "$user"},

        {
            "$project": {
                "_id": 0,
                "user_id": "$user._id",
                "quiz_id": 1,
                "username": "$user.username",
                "max_score": 1,
                "date": 1
            }
        },

        {"$sort": {"max_score": -1}},
        {"$limit": limit}
    ]

    raw_scores = list(db.scores.aggregate(pipeline))
    return raw_scores
