"""
Add a sample Math exam with MCQ questions
Run this script to create a complete exam in the database
"""
import asyncio
from datetime import datetime, timedelta
from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId

async def create_math_exam():
    # Connect to MongoDB
    client = AsyncIOMotorClient("mongodb://localhost:27017")
    db = client.proctoring
    exams = db.exams
    users = db.users
    
    # Get the first admin user
    admin = await users.find_one({"role": "admin"})
    if not admin:
        print("❌ No admin user found. Please create an admin account first.")
        client.close()
        return
    
    admin_id = str(admin["_id"])
    
    # Create exam with questions
    exam = {
        "title": "Mathematics Final Exam",
        "description": "Comprehensive math assessment covering basic algebra and arithmetic",
        "instructions": """
        Exam Instructions:
        
        1. Read each question carefully before answering
        2. Select the best answer from the options provided
        3. You have 60 minutes to complete all questions
        4. Do NOT switch tabs or leave the exam window
        5. Keep your face visible to the camera at all times
        6. Passing score: 70%
        
        Good luck!
        """,
        "created_by": admin_id,
        "status": "active",
        "start_time": datetime.utcnow(),
        "end_time": datetime.utcnow() + timedelta(days=7),  # Available for 7 days
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow(),
        "settings": {
            "duration_minutes": 60,
            "enable_face_detection": True,
            "enable_multiple_face_detection": True,
            "enable_head_movement_detection": True,
            "enable_eye_tracking": True,
            "enable_tab_switching_detection": True,
            "enable_mobile_detection": True,
            "max_violations_allowed": 5,
            "auto_submit_on_violations": False
        },
        "questions": [
            {
                "question_id": 1,
                "question_type": "multiple_choice",
                "question_text": "What is 15 + 28?",
                "points": 10,
                "options": [
                    {"option_id": "A", "text": "42", "is_correct": False},
                    {"option_id": "B", "text": "43", "is_correct": True},
                    {"option_id": "C", "text": "44", "is_correct": False},
                    {"option_id": "D", "text": "45", "is_correct": False}
                ],
                "explanation": "15 + 28 = 43"
            },
            {
                "question_id": 2,
                "question_type": "multiple_choice",
                "question_text": "Solve for x: 3x + 5 = 20",
                "points": 10,
                "options": [
                    {"option_id": "A", "text": "3", "is_correct": False},
                    {"option_id": "B", "text": "4", "is_correct": False},
                    {"option_id": "C", "text": "5", "is_correct": True},
                    {"option_id": "D", "text": "6", "is_correct": False}
                ],
                "explanation": "3x + 5 = 20 → 3x = 15 → x = 5"
            },
            {
                "question_id": 3,
                "question_type": "multiple_choice",
                "question_text": "What is the square root of 144?",
                "points": 10,
                "options": [
                    {"option_id": "A", "text": "10", "is_correct": False},
                    {"option_id": "B", "text": "11", "is_correct": False},
                    {"option_id": "C", "text": "12", "is_correct": True},
                    {"option_id": "D", "text": "13", "is_correct": False}
                ],
                "explanation": "√144 = 12 because 12 × 12 = 144"
            },
            {
                "question_id": 4,
                "question_type": "multiple_choice",
                "question_text": "What is 25% of 80?",
                "points": 10,
                "options": [
                    {"option_id": "A", "text": "15", "is_correct": False},
                    {"option_id": "B", "text": "20", "is_correct": True},
                    {"option_id": "C", "text": "25", "is_correct": False},
                    {"option_id": "D", "text": "30", "is_correct": False}
                ],
                "explanation": "25% of 80 = 0.25 × 80 = 20"
            },
            {
                "question_id": 5,
                "question_type": "multiple_choice",
                "question_text": "If a triangle has angles 60° and 70°, what is the third angle?",
                "points": 10,
                "options": [
                    {"option_id": "A", "text": "40°", "is_correct": False},
                    {"option_id": "B", "text": "50°", "is_correct": True},
                    {"option_id": "C", "text": "60°", "is_correct": False},
                    {"option_id": "D", "text": "70°", "is_correct": False}
                ],
                "explanation": "Sum of angles in triangle = 180°. 180° - 60° - 70° = 50°"
            },
            {
                "question_id": 6,
                "question_type": "multiple_choice",
                "question_text": "What is the area of a rectangle with length 8 and width 5?",
                "points": 10,
                "options": [
                    {"option_id": "A", "text": "13", "is_correct": False},
                    {"option_id": "B", "text": "26", "is_correct": False},
                    {"option_id": "C", "text": "40", "is_correct": True},
                    {"option_id": "D", "text": "80", "is_correct": False}
                ],
                "explanation": "Area = length × width = 8 × 5 = 40"
            },
            {
                "question_id": 7,
                "question_type": "multiple_choice",
                "question_text": "Simplify: 2(x + 3)",
                "points": 10,
                "options": [
                    {"option_id": "A", "text": "2x + 3", "is_correct": False},
                    {"option_id": "B", "text": "2x + 6", "is_correct": True},
                    {"option_id": "C", "text": "x + 6", "is_correct": False},
                    {"option_id": "D", "text": "2x + 5", "is_correct": False}
                ],
                "explanation": "2(x + 3) = 2x + 6 (distributive property)"
            },
            {
                "question_id": 8,
                "question_type": "multiple_choice",
                "question_text": "What is 7 × 8?",
                "points": 10,
                "options": [
                    {"option_id": "A", "text": "54", "is_correct": False},
                    {"option_id": "B", "text": "56", "is_correct": True},
                    {"option_id": "C", "text": "58", "is_correct": False},
                    {"option_id": "D", "text": "60", "is_correct": False}
                ],
                "explanation": "7 × 8 = 56"
            },
            {
                "question_id": 9,
                "question_type": "true_false",
                "question_text": "A prime number is divisible only by 1 and itself.",
                "points": 10,
                "options": [
                    {"option_id": "A", "text": "True", "is_correct": True},
                    {"option_id": "B", "text": "False", "is_correct": False}
                ],
                "explanation": "This is the definition of a prime number"
            },
            {
                "question_id": 10,
                "question_type": "multiple_choice",
                "question_text": "What is the value of π (pi) rounded to 2 decimal places?",
                "points": 10,
                "options": [
                    {"option_id": "A", "text": "3.12", "is_correct": False},
                    {"option_id": "B", "text": "3.14", "is_correct": True},
                    {"option_id": "C", "text": "3.16", "is_correct": False},
                    {"option_id": "D", "text": "3.18", "is_correct": False}
                ],
                "explanation": "π ≈ 3.14159... which rounds to 3.14"
            }
        ],
        "total_points": 100,
        "passing_score": 70
    }
    
    # Insert the exam
    result = await exams.insert_one(exam)
    
    print("=" * 60)
    print("EXAM CREATED SUCCESSFULLY!")
    print("=" * 60)
    print(f"Exam ID: {result.inserted_id}")
    print(f"Title: {exam['title']}")
    print(f"Total Questions: {len(exam['questions'])}")
    print(f"Total Points: {exam['total_points']}")
    print(f"Passing Score: {exam['passing_score']}%")
    print(f"Duration: {exam['settings']['duration_minutes']} minutes")
    print(f"Status: {exam['status']}")
    print()
    print("Students can now take this exam at:")
    print("   http://localhost:3000/dashboard")
    print()
    print("Admins can view exam details at:")
    print("   http://localhost:3000/admin")
    print("=" * 60)
    
    client.close()

if __name__ == "__main__":
    print("\nCreating Math Exam with Questions...\n")
    asyncio.run(create_math_exam())
