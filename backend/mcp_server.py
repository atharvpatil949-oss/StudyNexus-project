import sqlite3
import json

def init_db():
    db = sqlite3.connect("concierge.db")
    db.execute("""
    CREATE TABLE IF NOT EXISTS assignments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        description TEXT,
        status TEXT
    )
    """)
    db.execute("""
    CREATE TABLE IF NOT EXISTS lectures (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        start_time TEXT,
        end_time TEXT,
        professor TEXT,
        classroom TEXT
    )
    """)
    db.execute("""
    CREATE TABLE IF NOT EXISTS classrooms (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        capacity INTEGER
    )
    """)
    db.execute("""
    CREATE TABLE IF NOT EXISTS syllabus (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        subject TEXT,
        content TEXT
    )
    """)
    db.execute("""
    CREATE TABLE IF NOT EXISTS exams (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        subject TEXT,
        exam_date TEXT
    )
    """)
    db.execute("""
    CREATE TABLE IF NOT EXISTS grades (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        subject TEXT,
        credits INTEGER,
        grade_point REAL
    )
    """)
    
    # Insert mock data if empty
    cursor = db.cursor()
    cursor.execute("SELECT COUNT(*) FROM assignments")
    if cursor.fetchone()[0] == 0:
        db.execute("INSERT INTO assignments (title, description, status) VALUES ('CS101 Homework', 'Finish linked lists', 'pending')")
        db.execute("INSERT INTO assignments (title, description, status) VALUES ('Calculus Prep', 'Read chapter 4', 'pending')")
        db.execute("INSERT INTO lectures (title, start_time, end_time, professor, classroom) VALUES ('CS101 - Intro to CS', '2026-06-01T14:00:00', '2026-06-01T15:00:00', 'Dr. Smith', 'Hall A')")
        db.execute("INSERT INTO lectures (title, start_time, end_time, professor, classroom) VALUES ('MATH201 - Calculus', '2026-06-02T10:00:00', '2026-06-02T11:30:00', 'Dr. Jones', 'Room 302')")
        db.execute("INSERT INTO lectures (title, start_time, end_time, professor, classroom) VALUES ('PHYS101 - Physics', '2026-06-03T09:00:00', '2026-06-03T10:00:00', 'Dr. Brown', 'Hall B')")
        db.execute("INSERT INTO lectures (title, start_time, end_time, professor, classroom) VALUES ('CS202 - Data Structures', '2026-06-04T13:00:00', '2026-06-04T14:30:00', 'Dr. Smith', 'Hall A')")
        db.execute("INSERT INTO lectures (title, start_time, end_time, professor, classroom) VALUES ('MATH301 - Linear Algebra', '2026-06-05T11:00:00', '2026-06-05T12:00:00', 'Dr. Jones', 'Room 302')")
        db.execute("INSERT INTO lectures (title, start_time, end_time, professor, classroom) VALUES ('CS303 - Algorithms', '2026-06-06T15:00:00', '2026-06-06T16:30:00', 'Dr. White', 'Lab 1')")
        
        db.execute("INSERT INTO classrooms (name, capacity) VALUES ('Hall A', 200)")
        db.execute("INSERT INTO classrooms (name, capacity) VALUES ('Hall B', 150)")
        db.execute("INSERT INTO classrooms (name, capacity) VALUES ('Room 302', 50)")
        db.execute("INSERT INTO classrooms (name, capacity) VALUES ('Library Study Room 1', 10)")

        db.execute("INSERT INTO syllabus (subject, content) VALUES ('CS101', 'Week 1: Intro to Python. Week 2: Variables. Week 3: Data Structures (Lists, Dictionaries).')")
        db.execute("INSERT INTO syllabus (subject, content) VALUES ('MATH201', 'Week 1: Limits. Week 2: Derivatives. Week 3: Integrals and Applications.')")

        db.execute("INSERT INTO exams (subject, exam_date) VALUES ('CS101 Midterm', '2026-09-08')")
        db.execute("INSERT INTO exams (subject, exam_date) VALUES ('MATH201 Finals', '2026-10-15')")

        db.execute("INSERT INTO grades (subject, credits, grade_point) VALUES ('CS101', 4, 9.0)")
        db.execute("INSERT INTO grades (subject, credits, grade_point) VALUES ('MATH201', 3, 8.5)")
        db.execute("INSERT INTO grades (subject, credits, grade_point) VALUES ('PHYS101', 4, 8.0)")
    db.commit()
    return db

# Mocking MCP Server functionality as per the whitepaper
class MockMCPServer:
    def __init__(self):
        self.db = init_db()
        self.tools = {
            "query_tasks": self.query_assignments,
            "add_task": self.add_assignment,
            "query_timetable": self.query_timetable,
            "schedule_lecture": self.schedule_lecture,
            "query_vacant_classrooms": self.query_vacant_classrooms,
            "query_syllabus": self.query_syllabus,
            "query_exams": self.query_exams,
            "query_grades": self.query_grades,
            "toggle_task": self.toggle_task,
            "add_grade": self.add_grade
        }

    def toggle_task(self, kwargs):
        task_id = kwargs.get("id")
        if not task_id:
            return {"error": "Missing task id"}
        cursor = self.db.execute("SELECT status FROM assignments WHERE id = ?", (task_id,))
        row = cursor.fetchone()
        if not row:
            return {"error": "Task not found"}
        
        new_status = "completed" if row[0] == "pending" else "pending"
        self.db.execute("UPDATE assignments SET status = ? WHERE id = ?", (new_status, task_id))
        self.db.commit()
        return {"status": "success", "new_status": new_status}

    def add_grade(self, kwargs):
        subject = kwargs.get("subject")
        credits = kwargs.get("credits")
        points = kwargs.get("grade_point")
        if not subject or not credits or not points:
            return {"error": "Missing subject, credits, or points"}
        try:
            credits = int(credits)
            points = float(points)
        except ValueError:
            return {"error": "Invalid format for credits or points"}
            
        self.db.execute("INSERT INTO grades (subject, credits, grade_point) VALUES (?, ?, ?)", (subject, credits, points))
        self.db.commit()
        return {"status": "success", "message": "Grade added"}

    def query_grades(self, kwargs):
        cursor = self.db.execute("SELECT * FROM grades")
        rows = cursor.fetchall()
        columns = [desc[0] for desc in cursor.description]
        return [dict(zip(columns, row)) for row in rows]

    def query_exams(self, kwargs):
        cursor = self.db.execute("SELECT * FROM exams")
        rows = cursor.fetchall()
        columns = [desc[0] for desc in cursor.description]
        return [dict(zip(columns, row)) for row in rows]

    def query_syllabus(self, kwargs):
        cursor = self.db.execute("SELECT * FROM syllabus")
        rows = cursor.fetchall()
        columns = [desc[0] for desc in cursor.description]
        return [dict(zip(columns, row)) for row in rows]

    def query_assignments(self, kwargs):
        cursor = self.db.execute("SELECT * FROM assignments")
        rows = cursor.fetchall()
        columns = [desc[0] for desc in cursor.description]
        return [dict(zip(columns, row)) for row in rows]

    def add_assignment(self, kwargs):
        title = kwargs.get("title")
        description = kwargs.get("description", "")
        self.db.execute("INSERT INTO assignments (title, description, status) VALUES (?, ?, 'pending')", (title, description))
        self.db.commit()
        return {"status": "success", "message": "Assignment added"}

    def query_timetable(self, kwargs):
        cursor = self.db.execute("SELECT * FROM lectures")
        rows = cursor.fetchall()
        columns = [desc[0] for desc in cursor.description]
        return [dict(zip(columns, row)) for row in rows]

    def schedule_lecture(self, kwargs):
        title = kwargs.get("title")
        start = kwargs.get("start_time")
        end = kwargs.get("end_time")
        prof = kwargs.get("professor", "TBD")
        room = kwargs.get("classroom", "TBD")
        self.db.execute("INSERT INTO lectures (title, start_time, end_time, professor, classroom) VALUES (?, ?, ?, ?, ?)", (title, start, end, prof, room))
        self.db.commit()
        return {"status": "success", "message": "Lecture scheduled"}

    def query_vacant_classrooms(self, kwargs):
        date_str = kwargs.get("date", "2026-06-30")
        # For simplicity, find classrooms that have no lecture on the specified day
        cursor = self.db.execute("""
            SELECT name FROM classrooms 
            WHERE name NOT IN (
                SELECT classroom FROM lectures WHERE start_time LIKE ?
            )
        """, (date_str + '%',))
        return [{"classroom": row[0], "status": "vacant"} for row in cursor.fetchall()]

    def call_tool(self, name, kwargs):
        if name in self.tools:
            return self.tools[name](kwargs)
        return {"error": f"Tool '{name}' not found"}

if __name__ == "__main__":
    server = MockMCPServer()
    print("MCP Server DB Initialized with mock data.")
    print("Tasks:", server.call_tool("query_tasks", {}))
