"""
Automated Student Test Marks & Email Notifier

Creates an SQLite database of student records and subject marks,
computes total scores, percentages, and dense ranks using Pandas,
and dispatches individualized scorecards via Gmail SMTP.
"""

import os
import random
import sqlite3
import smtplib
from email.message import EmailMessage
import pandas as pd
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

EMAIL = os.getenv("SENDER_EMAIL")
PASSWORD = os.getenv("EMAIL_APP_PASSWORD")
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
DB_NAME = "umagin_test_marks.db"

# Set to False only when you are ready to send real emails
DRY_RUN = True

# 1. Reset and initialize SQLite database
if os.path.exists(DB_NAME):
    os.remove(DB_NAME)
    print(f"Removed existing {DB_NAME} to start fresh.")

with sqlite3.connect(DB_NAME) as conn:
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        reg_no INTEGER PRIMARY KEY,
        name TEXT,
        email TEXT
    )
    """)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS test_marks (
        reg_no INTEGER,
        subject TEXT,
        marks INTEGER
    )
    """)
    conn.commit()

print("Database and tables created.")

# 2. Insert anonymized student records (Safe for GitHub)
students = [
    ("Sarathi U", "student1001@example.com"),
    ("Jagadeeshwar KV", "student1002@example.com"),
    ("Vinitha M", "student1003@example.com"),
    ("Paveena P", "student1004@example.com"),
    ("Divyadharshini B", "student1005@example.com"),
    ("Thaslin Pothugunta", "student1006@example.com"),
    ("N Yasaswini", "student1007@example.com"),
    ("K Greeshma", "student1008@example.com"),
    ("Katam Anusha Rani", "student1009@example.com"),
    ("R Lakshmi Sravya", "student1010@example.com"),
    ("C Keerthi Reddy", "student1011@example.com"),
    ("Ambati Alekhya", "student1012@example.com"),
    ("Mekala Vindhya", "student1013@example.com"),
    ("Shaik Thouseeb", "student1014@example.com"),
    ("Mahalakshmi M", "student1015@example.com"),
    ("Vincy Mol V U", "student1016@example.com"),
    ("Dharshini S", "student1017@example.com"),
    ("Logeshwari M", "student1018@example.com"),
    ("Gayathri S", "student1019@example.com"),
    ("Sarmila N", "student1020@example.com"),
    ("Oviya S", "student1021@example.com"),
    ("Sangeetha K", "student1022@example.com"),
    ("KJ Raksheeth", "student1023@example.com"),
    ("J Vardhan", "student1024@example.com"),
    ("S Kalaivani", "student1025@example.com"),
    ("Vamsi Vardhan Reddy", "student1026@example.com"),
    ("Kirubha Sri K", "student1027@example.com"),
    ("K Arun Kumar Reddy", "student1028@example.com"),
    ("Thulasi Raja", "student1029@example.com"),
    ("Monishaa", "student1030@example.com"),
    ("Dhiyaneshwar S", "student1031@example.com"),
    ("Praveenkumar M", "student1032@example.com"),
    ("Pranav Priyan PK", "student1033@example.com"),
    ("Naveen Kumar P", "student1034@example.com"),
    ("Prakashraj R", "student1035@example.com"),
    ("Dharmesh K", "student1036@example.com"),
    ("Aravinth A", "student1037@example.com"),
    ("S Kowsalya", "student1038@example.com"),
    ("S Mohanachandran", "student1039@example.com"),
    ("M Lokesh Reddy", "student1040@example.com"),
    ("Sk Sanath", "student1041@example.com"),
    ("T Brahmendra", "student1042@example.com")
]

with sqlite3.connect(DB_NAME) as conn:
    cursor = conn.cursor()
    for i, s in enumerate(students, start=1001):
        cursor.execute("INSERT INTO students VALUES (?,?,?)", (i, s[0], s[1]))
    conn.commit()

print("Students inserted.")

# 3. Generate and insert sample test marks
subjects = [
    "Deep Learning",
    "Computer Vision",
    "Embedded IoT",
    "Data Warehouse",
    "Ethics and AI",
    "Renewable Energy Sources"
]

with sqlite3.connect(DB_NAME) as conn:
    cursor = conn.cursor()
    reg_numbers = cursor.execute("SELECT reg_no FROM students").fetchall()
    for (reg_no,) in reg_numbers:
        for subject in subjects:
            cursor.execute(
                "INSERT INTO test_marks VALUES (?,?,?)",
                (reg_no, subject, random.randint(55, 95))
            )
    conn.commit()

print("Test marks inserted.")

# 4. Aggregate marks and calculate ranks with Pandas
with sqlite3.connect(DB_NAME) as conn:
    students_df = pd.read_sql("SELECT * FROM students", conn)
    marks_df = pd.read_sql("SELECT * FROM test_marks", conn)

total_df = marks_df.groupby("reg_no")["marks"].sum().reset_index()
total_df["test_percentage"] = (total_df["marks"] / 600) * 100
total_df["test_rank"] = total_df["marks"].rank(
    ascending=False,
    method="dense"
).astype(int)

subject_rank_df = marks_df.copy()
subject_rank_df["subject_rank"] = subject_rank_df.groupby("subject")["marks"] \
    .rank(ascending=False, method="dense").astype(int)

print("\nTop 5 Overall Ranks:")
print(total_df.sort_values("test_rank").head())

# 5. Email dispatch function
def send_email(receiver: str, subject: str, body: str) -> None:
    if DRY_RUN:
        print(f"[DRY RUN] Would send email to {receiver}")
        return

    if not EMAIL or not PASSWORD:
        raise ValueError("SENDER_EMAIL or EMAIL_APP_PASSWORD missing in .env file.")

    msg = EmailMessage()
    msg["From"] = EMAIL
    msg["To"] = receiver
    msg["Subject"] = subject
    msg.set_content(body)

    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()
        server.login(EMAIL, PASSWORD)
        server.send_message(msg)

# 6. Build and send individualized scorecards
print("\nProcessing student emails...")
for _, student in students_df.iterrows():
    reg_no = student["reg_no"]
    name = student["name"]
    email = student["email"]

    student_marks = marks_df[marks_df["reg_no"] == reg_no]
    total = total_df[total_df["reg_no"] == reg_no].iloc[0]

    marks_text = "\n".join(
        f"{row['subject']}: {row['marks']}" for _, row in student_marks.iterrows()
    )

    body = f"""Hello {name},

TEST MARKS

{marks_text}

Total Test Marks : {int(total['marks'])} / 600
Test Percentage  : {round(float(total['test_percentage']), 2)}%
Overall Test Rank: {int(total['test_rank'])}

(This mail contains ONLY your test marks)

Regards,
Sangeetha
"""

    send_email(email, "TEST MARKS", body)
    if not DRY_RUN:
        print(f"Mail sent to {name} ({email})")