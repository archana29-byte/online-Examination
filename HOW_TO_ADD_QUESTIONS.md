# 📝 How to Add Exams with MCQ Questions

## Quick Start

### Option 1: Using the API Documentation (Easiest)

1. **Open API Docs**: http://localhost:8000/docs
2. **Login as Admin** to get your access token
3. **Use the endpoints below** to create exams with questions

---

## 📚 Creating an Exam with MCQ Questions

### Method 1: Simple Exam via API

Go to http://localhost:8000/docs and use **POST /api/exams**

```json
{
  "title": "Python Programming Quiz",
  "description": "Test your Python knowledge",
  "instructions": "Answer all questions. No external resources allowed.",
  "start_time": "2026-01-10T10:00:00",
  "end_time": "2026-01-10T12:00:00",
  "settings": {
    "duration_minutes": 30,
    "enable_face_detection": true,
    "enable_multiple_face_detection": true,
    "enable_head_movement_detection": true,
    "enable_eye_tracking": true,
    "enable_tab_switching_detection": true,
    "enable_mobile_detection": true,
    "max_violations_allowed": 5,
    "auto_submit_on_violations": false
  }
}
```

### Method 2: Create Exam with Questions Using MongoDB

Since the current system doesn't have a built-in question endpoint yet, you can add questions directly to the exam document in MongoDB:

#### Step 1: Create the exam first (using API above)

#### Step 2: Add questions to the exam in MongoDB

Connect to MongoDB and update the exam:

```javascript
// Connect to MongoDB
use proctoring

// Add questions to your exam
db.exams.updateOne(
  { "_id": ObjectId("YOUR_EXAM_ID_HERE") },
  {
    $set: {
      "questions": [
        {
          "question_id": 1,
          "question_type": "multiple_choice",
          "question_text": "What is the output of print(2 ** 3)?",
          "points": 5,
          "options": [
            { "option_id": "A", "text": "5", "is_correct": false },
            { "option_id": "B", "text": "6", "is_correct": false },
            { "option_id": "C", "text": "8", "is_correct": true },
            { "option_id": "D", "text": "9", "is_correct": false }
          ]
        },
        {
          "question_id": 2,
          "question_type": "multiple_choice",
          "question_text": "Which keyword is used to define a function in Python?",
          "points": 5,
          "options": [
            { "option_id": "A", "text": "function", "is_correct": false },
            { "option_id": "B", "text": "def", "is_correct": true },
            { "option_id": "C", "text": "func", "is_correct": false },
            { "option_id": "D", "text": "define", "is_correct": false }
          ]
        },
        {
          "question_id": 3,
          "question_type": "true_false",
          "question_text": "Python is a statically typed language.",
          "points": 5,
          "options": [
            { "option_id": "A", "text": "True", "is_correct": false },
            { "option_id": "B", "text": "False", "is_correct": true }
          ]
        }
      ],
      "total_points": 15,
      "passing_score": 60
    }
  }
)
```

---

## 🎯 Complete Example: Math Exam with 10 MCQs

Create a Python script to add a complete exam:

**File: `add_math_exam.py`**

```python
import asyncio
from datetime import datetime, timedelta
from motor.motor_asyncio import AsyncIOMotorClient

async def create_math_exam():
    client = AsyncIOMotorClient("mongodb://localhost:27017")
    db = client.proctoring
    exams = db.exams
    
    # Create exam with questions
    exam = {
        "title": "Mathematics Final Exam",
        "description": "Comprehensive math assessment covering algebra and geometry",
        "instructions": "Read each question carefully. Select the best answer. You have 60 minutes.",
        "created_by": "admin_user_id",  # Replace with actual admin ID
        "status": "active",
        "start_time": datetime.utcnow(),
        "end_time": datetime.utcnow() + timedelta(hours=2),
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
                ]
            },
            {
                "question_id": 2,
                "question_type": "multiple_choice",
                "question_text": "Solve: 3x + 5 = 20. What is x?",
                "points": 10,
                "options": [
                    {"option_id": "A", "text": "3", "is_correct": False},
                    {"option_id": "B", "text": "4", "is_correct": False},
                    {"option_id": "C", "text": "5", "is_correct": True},
                    {"option_id": "D", "text": "6", "is_correct": False}
                ]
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
                ]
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
                ]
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
                ]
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
                ]
            },
            {
                "question_id": 7,
                "question_type": "multiple_choice",
                "question_text": "Simplify: 2(x + 3) = ?",
                "points": 10,
                "options": [
                    {"option_id": "A", "text": "2x + 3", "is_correct": False},
                    {"option_id": "B", "text": "2x + 6", "is_correct": True},
                    {"option_id": "C", "text": "x + 6", "is_correct": False},
                    {"option_id": "D", "text": "2x + 5", "is_correct": False}
                ]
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
                ]
            },
            {
                "question_id": 9,
                "question_type": "true_false",
                "question_text": "A prime number is divisible only by 1 and itself.",
                "points": 10,
                "options": [
                    {"option_id": "A", "text": "True", "is_correct": True},
                    {"option_id": "B", "text": "False", "is_correct": False}
                ]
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
                ]
            }
        ],
        "total_points": 100,
        "passing_score": 70
    }
    
    result = await exams.insert_one(exam)
    print(f"✅ Created exam with ID: {result.inserted_id}")
    print(f"   Title: {exam['title']}")
    print(f"   Total Questions: {len(exam['questions'])}")
    print(f"   Total Points: {exam['total_points']}")
    
    client.close()

if __name__ == "__main__":
    asyncio.run(create_math_exam())
```

Run it:
```bash
cd backend
python add_math_exam.py
```

---

## 📋 Question Format Templates

### Multiple Choice Question
```json
{
  "question_id": 1,
  "question_type": "multiple_choice",
  "question_text": "Your question here?",
  "points": 10,
  "options": [
    {"option_id": "A", "text": "Option A", "is_correct": false},
    {"option_id": "B", "text": "Option B", "is_correct": true},
    {"option_id": "C", "text": "Option C", "is_correct": false},
    {"option_id": "D", "text": "Option D", "is_correct": false}
  ],
  "explanation": "Optional: Why B is correct"
}
```

### True/False Question
```json
{
  "question_id": 2,
  "question_type": "true_false",
  "question_text": "Your true/false statement here.",
  "points": 5,
  "options": [
    {"option_id": "A", "text": "True", "is_correct": true},
    {"option_id": "B", "text": "False", "is_correct": false}
  ]
}
```

---

## 🚀 Quick Commands

### Connect to MongoDB
```bash
# Windows
mongo

# Or using MongoDB Compass
# URL: mongodb://localhost:27017
```

### View All Exams
```javascript
use proctoring
db.exams.find().pretty()
```

### View Specific Exam
```javascript
db.exams.findOne({title: "Math Exam"})
```

### Update Exam Questions
```javascript
db.exams.updateOne(
  {title: "Your Exam Title"},
  {$set: {questions: [...your questions array...]}}
)
```

---

## 📝 Need More Help?

1. **Check existing exams**: 
   - Open MongoDB: `mongo`
   - Run: `use proctoring`
   - Run: `db.exams.find()`

2. **API Documentation**: http://localhost:8000/docs

3. **Test with sample exam**: Run the `add_math_exam.py` script above

4. **Frontend will show questions**: Once exam is created with questions, students will see them when taking the exam

---

## 🎓 Pro Tips

- **Question IDs**: Should be sequential (1, 2, 3, ...)
- **Points**: Total points should add up to your `total_points` field
- **Correct Answer**: Set `is_correct: true` for ONLY ONE option
- **Option IDs**: Use A, B, C, D for consistency
- **Time**: Make sure `duration_minutes` is reasonable for number of questions
- **Status**: Set to "active" so students can see it

---

Ready to create your first exam? Start with the simple `add_math_exam.py` script! 🚀
