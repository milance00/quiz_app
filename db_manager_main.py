from db import get_connection
from bson import ObjectId

def fetch_playable_quizzes_and_max_score(player_id, limit=0, offset=0):
    db = get_connection()

    pipeline = [
        {
            "$match": {
                "$expr": {
                    "$gte": [
                        { 
                            "$add": ["$multiple_choice_question_count", "$open_answer_question_count"] 
                        }, 
                        20
                    ]
                }
            }
        },
        {
            "$lookup": {
                "from": "scores",
                "let": {"quizId": "$_id"},
                "pipeline": [
                    {
                        "$match": {
                            "$expr": {
                                "$and": [
                                    {"$eq": ["$quiz_id", "$$quizId"]},
                                    {"$eq": ["$user_id", ObjectId(player_id)]}
                                ]
                            }
                        }
                    },
                    {"$sort": {"max_score": -1}},
                    {"$limit": 1},
                    {"$project": {"_id": 0, "max_score": 1}}
                ],
                "as": "user_score"
            }
        },
        {
            "$addFields": {
                "max_score": {
                    "$ifNull": [{"$arrayElemAt": ["$user_score.max_score", 0]}, 0]
                }
            }
        },
        {
            "$project": {
                "quiz_name": 1,
                "category": 1,
                "max_score": 1
            }
        },
        {"$sort": {"_id": -1}},
        {"$skip": offset},
    ]

    if limit > 0:
        pipeline.append({"$limit": limit})

    results = list(db.quizzes.aggregate(pipeline))
    return results



def fetch_number_of_playable_quizzes():
    db = get_connection()
    return db.quizzes.count_documents({
        "$expr": {
            "$gte": [{ "$add": ["$multiple_choice_question_count", "$open_answer_question_count"]}, 20]
        }
    })

