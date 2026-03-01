from db import get_connection
from bson import ObjectId

### USERS ###

def fetch_number_of_users():
    db = get_connection()
    return db.users.count_documents({})   


def fetch_users(limit=9, offset=0):
    db = get_connection()
    cursor = db.users.find(
        {},   
        {
            "_id": 1,
            "username": 1,
            "email": 1,
            "first_name": 1,
            "last_name": 1,
            "created_at": 1,
            "admin": 1
        }
    ).sort("_id", 1).skip(offset).limit(limit)

    return list(cursor)

def delete_user(user_id):
    db = get_connection()
    uid = ObjectId(user_id)

    result_user = db.users.delete_one({"_id": uid})
    result_scores = db.scores.delete_many({"user_id": uid})

    return {
        "user_deleted": result_user.deleted_count > 0,
        "scores_deleted": result_scores.deleted_count
    }

### QUIZZES ###


def fetch_number_of_quizzes():
    db = get_connection()
    return db.quizzes.count_documents({})   


def fetch_quizzes(limit=8, offset=0):
    db = get_connection()
    cursor = db.quizzes.find(
        {},   
        {
            "_id": 1,
            "quiz_name": 1,
            "category": 1,
            "multiple_choice_question_count": 1 ,  
            "open_answer_question_count": 1   
        }
    ).sort("_id", -1).skip(offset).limit(limit)   
    return list(cursor)

def add_quiz(name, category):
    db = get_connection()

    db.quizzes.insert_one({
        "quiz_name": name,
        "category": category,
        "multiple_choice_question_count": 0,  
        "open_answer_question_count": 0
    })




def delete_quiz(quiz_id):
    db = get_connection()
    qid = ObjectId(quiz_id)

    result_quiz = db.quizzes.delete_one({"_id": qid})

    result_scores = db.scores.delete_many({"quiz_id": qid})

    result_questions = db.questions.delete_many({"quiz_id": qid})

    return {
        "quiz_deleted": result_quiz.deleted_count > 0,
        "scores_deleted": result_scores.deleted_count,
        "questions_deleted": result_questions.deleted_count
    }




def update_quiz(name: str, category: str, quiz_id: ObjectId = None) -> bool:
    if not quiz_id:
        return False

    db = get_connection()
    
    result = db.quizzes.update_one(
        {"_id": quiz_id},
        {"$set": {"quiz_name": name, "category": category}}
    )

    return result.modified_count > 0



### QUESTIONS ###

def fetch_multiple_choice_questions(quiz_id, limit, offset):
    db = get_connection()
    cursor = db.questions.find(
        {"quiz_id": ObjectId(quiz_id),
        "type": "multiple_choice" 
        },
        {
            "_id": 1,
            "quiz_id": 1,
            "question_text": 1,
            "type": 1,
            "answers": 1
        }
    ).sort("_id", 1).skip(offset).limit(limit)
    return list(cursor)

def fetch_open_answer_questions(quiz_id, limit, offset):
    db = get_connection()
    cursor = db.questions.find(
        {"quiz_id": ObjectId(quiz_id),
        "type": "open_answer" 
        },
        {
            "_id": 1,
            "quiz_id": 1,
            "question_text": 1,
            "type": 1,
            "open_question_answers": 1
        }
    ).sort("_id", 1).skip(offset).limit(limit)
    return list(cursor)



def fetch_number_of_questions(quiz_id):
    db = get_connection()
    return db.questions.count_documents({"quiz_id": ObjectId(quiz_id)})

def add_multiple_choice_question(question_text: str, answers: list, correct_answer: int,quiz_id: ObjectId):
 
    db = get_connection()

    answer_docs = [
        {"text": ans, "is_correct": (i == correct_answer)}
        for i, ans in enumerate(answers, start=1)
    ]

    try:
        result = db.questions.insert_one({
            "quiz_id": ObjectId(quiz_id),
            "question_text": question_text,
            "type": "multiple_choice",
            "answers": answer_docs
        })

        if result.inserted_id:
            db.quizzes.update_one(
                {"_id": ObjectId(quiz_id)},
                {"$inc": {"multiple_choice_question_count": 1}}
            )
        return True
    except Exception as e:
        print(f"Greška prilikom dodavanja pitanja: {e}")
        return False
    
def add_open_answer_question(question_text: str, correct_answer: list, quiz_id: ObjectId):
 
    db = get_connection()



    try:
        result = db.questions.insert_one({
            "quiz_id": ObjectId(quiz_id),
            "question_text": question_text,
            "type": "open_answer",
            "open_question_answers": correct_answer
        })

        if result.inserted_id:
            db.quizzes.update_one(
                {"_id": ObjectId(quiz_id)},
                {"$inc": {"open_answer_question_count": 1}}
            )
        return True
    except Exception as e:
        print(f"Greška prilikom dodavanja pitanja: {e}")
        return False


def delete_question(question_id, quiz_id, type_of_question: str):
    db = get_connection()

    result = db.questions.delete_one({"_id": ObjectId(question_id)})

    if result.deleted_count > 0:
        update_field = {}
        if type_of_question == "multiple_choice":
            update_field = {"$inc": {"multiple_choice_question_count": -1}}
        elif type_of_question == "open_answer":
            update_field = {"$inc": {"open_answer_question_count": -1}}

        if update_field:
            db.quizzes.update_one(
                {"_id": ObjectId(quiz_id)},
                update_field
            )

        return True
    return False




def modify_multiple_choice_question(question_id, question_text, answers, correct_answer) -> bool:
    db = get_connection()

    answer_docs = [
        {"text": ans, "is_correct": (i == correct_answer)}
        for i, ans in enumerate(answers, start=1)
    ]

    result = db.questions.update_one(
        {"_id": ObjectId(question_id)},
        {"$set": {
            "question_text": question_text,
            "answers": answer_docs
        }}
    )

    return result.modified_count > 0


def modify_open_answer_question(question_id, question_text, correct_answers_list: list[str]) -> bool:
    db = get_connection()

    result = db.questions.update_one(
        {"_id": ObjectId(question_id)},
        {"$set": {
            "question_text": question_text,
            "open_question_answers": correct_answers_list
        }}
    )

    return result.modified_count > 0
