// Initialize ProctorAI database
db = db.getSiblingDB('proctoring');

// Create collections
db.createCollection('users');
db.createCollection('exams');
db.createCollection('exam_sessions');
db.createCollection('violations');
db.createCollection('evidence');

// Create indexes
db.users.createIndex({ "email": 1 }, { unique: true });
db.users.createIndex({ "role": 1 });

db.exams.createIndex({ "created_by": 1 });
db.exams.createIndex({ "status": 1 });
db.exams.createIndex({ "start_time": 1 });

db.exam_sessions.createIndex({ "exam_id": 1, "user_id": 1 });
db.exam_sessions.createIndex({ "status": 1 });
db.exam_sessions.createIndex({ "started_at": 1 });

db.violations.createIndex({ "session_id": 1 });
db.violations.createIndex({ "violation_type": 1 });
db.violations.createIndex({ "timestamp": 1 });
db.violations.createIndex({ "severity": 1 });

db.evidence.createIndex({ "violation_id": 1 });
db.evidence.createIndex({ "session_id": 1 });

print('ProctorAI database initialized successfully!');
