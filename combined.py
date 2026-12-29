
import csv
import json
import os

# ================= FILE NAMES =================

QUESTION_FILE = "questions.csv"
STUDENT_FILE = "students.json"
EXAM_FILE = "exams.json"
RESULT_FILE = "results.csv"

RESULT_FIELDS = [
    "ExamID", "StudentID", "Name", "Subject",
    "Marks", "TotalMarks", "Responses"
]

QUESTION_FIELDS = [
    "QuestionID", "Subject", "Question",
    "OptionA", "OptionB", "OptionC",
    "OptionD", "CorrectAnswer"
]


# ================= FILE HANDLING =================

def initialize_files():

    if not os.path.exists(QUESTION_FILE):
        with open(QUESTION_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(QUESTION_FIELDS)

    if not os.path.exists(RESULT_FILE):
        with open(RESULT_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(RESULT_FIELDS)

    if not os.path.exists(STUDENT_FILE):
        with open(STUDENT_FILE, "w") as f:
            json.dump({}, f, indent=4)

    if not os.path.exists(EXAM_FILE):
        with open(EXAM_FILE, "w") as f:
            json.dump({}, f, indent=4)


def read_questions():

    with open(QUESTION_FILE, "r", newline="") as f:
        return list(csv.DictReader(f))


def write_questions(questions):

    with open(QUESTION_FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=QUESTION_FIELDS)
        writer.writeheader()
        writer.writerows(questions)


def read_json(filename, default):

    with open(filename, "r") as f:
        return json.load(f)


def write_json(filename, data):

    with open(filename, "w") as f:
        json.dump(data, f, indent=4)


def read_results():

    with open(RESULT_FILE, "r", newline="") as f:
        return list(csv.DictReader(f))


def write_results(results):

    with open(RESULT_FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=RESULT_FIELDS)
        writer.writeheader()
        writer.writerows(results)


# ================= PART A: QUESTION BANK =================

def add_question():

    qid = input("Enter Question ID: ")

    questions = read_questions()

    for q in questions:
        if q["QuestionID"] == qid:
            print("Question ID already exists!")
            return

    subject = input("Enter Subject: ")
    question = input("Enter Question: ")

    a = input("Enter Option A: ")
    b = input("Enter Option B: ")
    c = input("Enter Option C: ")
    d = input("Enter Option D: ")

    answer = input("Enter Correct Answer (A/B/C/D): ").upper()

    if answer not in ["A", "B", "C", "D"]:
        print("Invalid correct answer!")
        return

    questions.append({
        "QuestionID": qid,
        "Subject": subject,
        "Question": question,
        "OptionA": a,
        "OptionB": b,
        "OptionC": c,
        "OptionD": d,
        "CorrectAnswer": answer
    })

    write_questions(questions)

    print("Question added successfully!")


def display_questions(questions=None):

    if questions is None:
        questions = read_questions()

    if not questions:
        print("No questions found!")
        return

    for q in questions:

        print("\nQuestion ID:", q["QuestionID"])
        print("Subject:", q["Subject"])
        print("Question:", q["Question"])

        print("A.", q["OptionA"])
        print("B.", q["OptionB"])
        print("C.", q["OptionC"])
        print("D.", q["OptionD"])

        print("Correct Answer:", q["CorrectAnswer"])


def search_question():

    key = input("Enter Question ID or Subject: ").lower()

    questions = read_questions()

    found = [
        q for q in questions
        if q["QuestionID"].lower() == key
        or q["Subject"].lower() == key
    ]

    if found:
        display_questions(found)
    else:
        print("Question not found!")


def update_question():

    qid = input("Enter Question ID to update: ")

    questions = read_questions()

    for q in questions:

        if q["QuestionID"] == qid:

            print("Press Enter to keep the old value.")

            for field in [
                "Subject", "Question", "OptionA",
                "OptionB", "OptionC", "OptionD"
            ]:

                new_value = input(
                    field + " [" + q[field] + "]: "
                )

                if new_value:
                    q[field] = new_value

            ans = input(
                "Correct Answer [" + q["CorrectAnswer"] + "]: "
            ).upper()

            if ans:
                if ans not in ["A", "B", "C", "D"]:
                    print("Invalid answer! Update cancelled.")
                    return

                q["CorrectAnswer"] = ans

            write_questions(questions)

            print("Question updated successfully!")
            return

    print("Question ID not found!")


def delete_question():

    qid = input("Enter Question ID to delete: ")

    questions = read_questions()

    updated = [
        q for q in questions
        if q["QuestionID"] != qid
    ]

    if len(updated) == len(questions):
        print("Question ID not found!")
        return

    write_questions(updated)

    print("Question deleted successfully!")


def subject_wise():

    subject = input("Enter Subject: ").lower()

    questions = read_questions()

    found = [
        q for q in questions
        if q["Subject"].lower() == subject
    ]

    if found:
        display_questions(found)
    else:
        print("No questions found for this subject!")


def question_menu():

    while True:

        print("\n===== QUESTION BANK MANAGEMENT =====")
        print("1. Add Question")
        print("2. Display All Questions")
        print("3. Search Question")
        print("4. Update Question")
        print("5. Delete Question")
        print("6. Subject-wise Questions")
        print("7. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == "1":
            add_question()

        elif choice == "2":
            display_questions()

        elif choice == "3":
            search_question()

        elif choice == "4":
            update_question()

        elif choice == "5":
            delete_question()

        elif choice == "6":
            subject_wise()

        elif choice == "7":
            break

        else:
            print("Invalid choice!")


# ================= PART B: EXAMINATION MANAGEMENT =================

def register_student():

    students = read_json(STUDENT_FILE, {})

    sid = input("Enter Student ID: ")

    if sid in students:
        print("Student ID already exists!")
        return

    name = input("Enter Student Name: ")

    students[sid] = name

    write_json(STUDENT_FILE, students)

    print("Student registered successfully!")


def create_exam():

    exams = read_json(EXAM_FILE, {})

    eid = input("Enter Exam ID: ")

    if eid in exams:
        print("Exam ID already exists!")
        return

    subject = input("Enter Subject: ")

    try:
        duration = int(input("Enter Duration in minutes: "))
        total_marks = float(input("Enter Total Marks: "))

        if duration <= 0 or total_marks <= 0:
            print("Duration and marks must be positive!")
            return

    except ValueError:
        print("Enter valid numerical values!")
        return

    questions = [
        q for q in read_questions()
        if q["Subject"].lower() == subject.lower()
    ]

    if not questions:
        print("No questions available for this subject!")
        return

    exams[eid] = {
        "Subject": subject,
        "Duration": duration,
        "TotalMarks": total_marks
    }

    write_json(EXAM_FILE, exams)

    print("Examination created successfully!")


def attempt_exam():

    students = read_json(STUDENT_FILE, {})
    exams = read_json(EXAM_FILE, {})
    results = read_results()

    sid = input("Enter Student ID: ")

    if sid not in students:
        print("Student not registered!")
        return

    eid = input("Enter Exam ID: ")

    if eid not in exams:
        print("Examination not found!")
        return

    # Prevent the same student from attempting
    # the same examination more than once.

    for r in results:
        if r["ExamID"] == eid and r["StudentID"] == sid:
            print("You have already attempted this examination!")
            return

    exam = exams[eid]

    questions = [
        q for q in read_questions()
        if q["Subject"].lower() == exam["Subject"].lower()
    ]

    if not questions:
        print("No questions available!")
        return

    print("\n===== EXAMINATION =====")
    print("Student:", students[sid])
    print("Subject:", exam["Subject"])
    print("Duration:", exam["Duration"], "minutes")
    print("Total Marks:", exam["TotalMarks"])

    answers = {}

    for i, q in enumerate(questions):

        print("\nQuestion", i + 1)
        print(q["Question"])

        print("A.", q["OptionA"])
        print("B.", q["OptionB"])
        print("C.", q["OptionC"])
        print("D.", q["OptionD"])

        while True:
            ans = input("Enter answer (A/B/C/D): ").upper()

            if ans in ["A", "B", "C", "D"]:
                break

            print("Invalid answer! Enter A, B, C or D.")

        answers[q["QuestionID"]] = ans

    # Calculate examination score

    correct = 0

    for q in questions:
        if answers[q["QuestionID"]] == q["CorrectAnswer"]:
            correct += 1

    total_questions = len(questions)

    score = round(
        (correct / total_questions) * exam["TotalMarks"], 2
    )

    responses = {}

    for q in questions:
        responses[q["QuestionID"]] = (
            1 if answers[q["QuestionID"]] == q["CorrectAnswer"]
            else 0
        )

    # Save examination result

    results.append({
        "ExamID": eid,
        "StudentID": sid,
        "Name": students[sid],
        "Subject": exam["Subject"],
        "Marks": score,
        "TotalMarks": exam["TotalMarks"],
        "Responses": json.dumps(responses)
    })

    write_results(results)

    print("\n===== EXAMINATION RESULT =====")
    print("Student Name:", students[sid])
    print("Correct Answers:", correct, "/", total_questions)
    print("Score:", score, "/", exam["TotalMarks"])

    print("Examination submitted successfully!")


def exam_menu():

    while True:

        print("\n===== EXAMINATION MANAGEMENT =====")
        print("1. Register Student")
        print("2. Create Examination")
        print("3. Attempt Examination")
        print("4. Display Students")
        print("5. Display Examinations")
        print("6. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == "1":
            register_student()

        elif choice == "2":
            create_exam()

        elif choice == "3":
            attempt_exam()

        elif choice == "4":
            print(read_json(STUDENT_FILE, {}))

        elif choice == "5":
            print(read_json(EXAM_FILE, {}))

        elif choice == "6":
            break

        else:
            print("Invalid choice!")


# ================= PART C: RESULT ANALYTICS =================

PASS_PERCENT = 40


def get_total(student):

    return float(student["Marks"])


def top_3_students():

    results = read_results()

    ranked = sorted(
        results,
        key=get_total,
        reverse=True
    )

    print("\n===== TOP 3 STUDENTS =====")

    for i, s in enumerate(ranked[:3], 1):

        print(
            i, ".", s["Name"],
            "| ID:", s["StudentID"],
            "| Subject:", s["Subject"],
            "| Marks:", s["Marks"], "/", s["TotalMarks"]
        )

    if not ranked:
        print("No examination results available!")


def average_exam_score():

    results = read_results()

    if not results:
        print("No results available!")
        return

    average = sum(
        float(r["Marks"]) for r in results
    ) / len(results)

    print("Average Examination Score:", round(average, 2))


def failed_students():

    results = read_results()

    print("\n===== FAILED STUDENTS =====")

    found = False

    for s in results:

        marks = float(s["Marks"])
        total = float(s["TotalMarks"])

        if marks < total * PASS_PERCENT / 100:

            found = True

            print(
                s["Name"],
                "| Student ID:", s["StudentID"],
                "| Subject:", s["Subject"],
                "| Marks:", marks
            )

    if not found:
        print("No failed students!")


def subject_wise_performance():

    results = read_results()

    if not results:
        print("No results available!")
        return

    subjects = set(r["Subject"] for r in results)

    print("\n===== SUBJECT-WISE PERFORMANCE =====")

    for sub in sorted(subjects):

        records = [
            r for r in results
            if r["Subject"] == sub
        ]

        percentages = [
            float(r["Marks"]) / float(r["TotalMarks"]) * 100
            for r in records
        ]

        print(
            sub,
            "| Average:", round(sum(percentages) / len(percentages), 2), "%",
            "| Highest:", round(max(percentages), 2), "%",
            "| Lowest:", round(min(percentages), 2), "%"
        )


def pass_percentage():

    results = read_results()

    if not results:
        print("No results available!")
        return

    passed = 0

    for r in results:

        marks = float(r["Marks"])
        total = float(r["TotalMarks"])

        if marks >= total * PASS_PERCENT / 100:
            passed += 1

    percentage = (passed / len(results)) * 100

    print(
        "Pass Percentage:",
        round(percentage, 2), "%"
    )

    print("Passed:", passed, "/", len(results))


def difficult_questions():

    results = read_results()

    if not results:
        print("No results available!")
        return

    incorrect_counts = {}

    for r in results:

        responses = json.loads(r["Responses"])

        for qid, response in responses.items():

            if qid not in incorrect_counts:
                incorrect_counts[qid] = 0

            if response == 0:
                incorrect_counts[qid] += 1

    print("\n===== DIFFICULT QUESTIONS =====")

    ranked = sorted(
        incorrect_counts.items(),
        key=lambda item: item[1],
        reverse=True
    )

    for qid, wrong in ranked:

        percentage = (wrong / len(results)) * 100

        print(
            qid,
            "| Incorrect Responses:", wrong,
            "| Percentage:", round(percentage, 2), "%"
        )


def analytics_menu():

    while True:

        print("\n===== RESULT ANALYTICS =====")
        print("1. Display Top 3 Students")
        print("2. Average Examination Scores")
        print("3. Identify Failed Students")
        print("4. Subject-wise Performance")
        print("5. Calculate Pass Percentage")
        print("6. Identify Difficult Questions")
        print("7. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == "1":
            top_3_students()

        elif choice == "2":
            average_exam_score()

        elif choice == "3":
            failed_students()

        elif choice == "4":
            subject_wise_performance()

        elif choice == "5":
            pass_percentage()

        elif choice == "6":
            difficult_questions()

        elif choice == "7":
            break

        else:
            print("Invalid choice!")


# ================= PART D: REPORTS AND DATA MANAGEMENT =================

def reports_menu():

    while True:

        print("\n===== REPORTS AND DATA MANAGEMENT =====")
        print("1. Save Question Bank")
        print("2. Save Student Details")
        print("3. Save Examination Results")
        print("4. Load Previous Records")
        print("5. Student-wise Report")
        print("6. Subject-wise Report")
        print("7. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == "1":

            write_questions(read_questions())
            print("Question bank saved successfully!")

        elif choice == "2":

            write_json(
                STUDENT_FILE,
                read_json(STUDENT_FILE, {})
            )

            print("Student details saved successfully!")

        elif choice == "3":

            write_results(read_results())
            print("Examination results saved successfully!")

        elif choice == "4":

            records = read_results()

            if records:
                for r in records:
                    print(r)
            else:
                print("No previous records!")

        elif choice == "5":

            sid = input("Enter Student ID: ")

            records = [
                r for r in read_results()
                if r["StudentID"].lower() == sid.lower()
            ]

            if records:

                print("\n===== STUDENT REPORT =====")

                for r in records:

                    print("Name:", r["Name"])
                    print("Subject:", r["Subject"])
                    print("Marks:", r["Marks"], "/", r["TotalMarks"])
                    print("Exam ID:", r["ExamID"])

            else:
                print("No student records found!")

        elif choice == "6":

            subject = input("Enter Subject: ").lower()

            records = [
                r for r in read_results()
                if r["Subject"].lower() == subject
            ]

            if records:

                print("\n===== SUBJECT REPORT =====")

                for r in records:

                    print(
                        r["Name"],
                        "| Marks:", r["Marks"],
                        "/", r["TotalMarks"]
                    )

            else:
                print("No subject records found!")

        elif choice == "7":
            break

        else:
            print("Invalid choice!")


# ================= MAIN PROGRAM =================

def main():

    initialize_files()

    while True:

        print("\n================================")
        print("       EXAMEASE SYSTEM")
        print(" ONLINE EXAMINATION & RESULT ANALYSIS")
        print("================================")

        print("1. Question Bank Management")
        print("2. Examination Management")
        print("3. Result Analytics")
        print("4. Reports and Data Management")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            question_menu()

        elif choice == "2":
            exam_menu()

        elif choice == "3":
            analytics_menu()

        elif choice == "4":
            reports_menu()

        elif choice == "5":
            print("Thank you for using ExamEase!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
