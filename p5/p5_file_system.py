# Name: Raven Kristian Abarintos
# Section: IV-BSIT C
# Activity: P5
# Date: 2026-11-15

from pathlib import Path

DATA_FILE = Path(__file__).with_name("students.txt")

def load_records():
    records = []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.rstrip("\n").split("|")
                if len(parts) == 4:
                    records.append({
                        "id": parts[0], "name": parts[1],
                        "course": parts[2], "average": parts[3]
                    })
    except FileNotFoundError:
        pass
    return records

def save_records(records):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        for record in records:
            file.write(f"{record['id']}|{record['name']}|{record['course']}|{record['average']}\n")

def find_by_id(records, student_id):
    return next((record for record in records if record["id"] == student_id), None)

def add_record(records):
    student_id = input("Student ID: ").strip()
    if not student_id or find_by_id(records, student_id):
        print("ID is empty or already exists.")
        return
    name = input("Full name: ").strip()
    course = input("Course/Section: ").strip()
    try:
        average = float(input("General average (0-100): "))
        if not 0 <= average <= 100:
            raise ValueError("Average must be from 0 to 100.")
    except ValueError as error:
        print("Invalid average:", error)
        return
    if not name or not course:
        print("Name and course/section are required.")
        return
    records.append({"id": student_id, "name": name, "course": course, "average": f"{average:.2f}"})
    save_records(records)
    print("Student record saved.")

def display_records(records):
    if not records:
        print("No student records found.")
        return
    print("\nID | FULL NAME | COURSE/SECTION | AVERAGE")
    for r in records:
        print(f"{r['id']} | {r['name']} | {r['course']} | {r['average']}")

def search_record(records):
    record = find_by_id(records, input("Enter student ID: ").strip())
    if record:
        print(record)
    else:
        print("Student ID not found.")

def update_record(records):
    student_id = input("Enter ID to update: ").strip()
    record = find_by_id(records, student_id)
    if not record:
        print("Student ID not found.")
        return
    print("Press Enter to keep the current value.")
    name = input(f"Full name [{record['name']}]: ").strip()
    course = input(f"Course/Section [{record['course']}]: ").strip()
    average_text = input(f"Average [{record['average']}]: ").strip()
    if name: record["name"] = name
    if course: record["course"] = course
    if average_text:
        try:
            average = float(average_text)
            if not 0 <= average <= 100: raise ValueError
            record["average"] = f"{average:.2f}"
        except ValueError:
            print("Invalid average. No changes saved.")
            return
    save_records(records)
    print("Record updated.")

def main():
    print("STUDENT INFORMATION FILE SYSTEM")
    print("Name: Raven Kristian Abarintos | Section: IV-BSIT C")
    records = load_records()
    while True:
        print("\n1. Add\n2. Display all\n3. Search by ID\n4. Update\n5. Exit")
        choice = input("Choose: ").strip()
        if choice == "1": add_record(records)
        elif choice == "2": display_records(records)
        elif choice == "3": search_record(records)
        elif choice == "4": update_record(records)
        elif choice == "5":
            print("Records are stored in", DATA_FILE.name)
            break
        else: print("Invalid menu choice.")

if __name__ == "__main__":
    main()
