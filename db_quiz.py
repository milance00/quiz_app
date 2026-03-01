from Question import QuestionFactory
from db import get_connection
from bson import ObjectId
import datetime


def fetch_questions(quiz_id):
    db = get_connection()
    pipeline = [
        {"$match": {"quiz_id": ObjectId(quiz_id)}}
    ]
    return [QuestionFactory.create(q) for q in db.questions.aggregate(pipeline)]


def fetch_random_questions(quiz_id, limit):
    db = get_connection()
    pipeline = [
        {"$match": {"quiz_id": ObjectId(quiz_id)}},
        {"$sample": {"size": limit}}
    ]
    return [QuestionFactory.create(q) for q in db.questions.aggregate(pipeline)]


def save_score(player_id, quiz_id, score):
    db = get_connection()
    now = datetime.datetime.now()

    db.scores.insert_one({
        "user_id": ObjectId(player_id),
        "quiz_id": ObjectId(quiz_id),
        "max_score": score,
        "date": now
    })