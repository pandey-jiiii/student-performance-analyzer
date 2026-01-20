import numpy as np

def load_data(filename):
    data = np.genfromtxt(filename, delimiter=",", skip_header=1)
    rolls = data[:, 0].astype(int)
    marks = data[:, 1:]
    return rolls, marks

def class_average(marks):
    return np.mean(marks)

def subject_wise_average(marks):
    return np.mean(marks, axis=0)

def find_topper(marks, rolls):
    total_marks = marks.sum(axis=1)
    topper_index = np.argmax(total_marks)
    return rolls[topper_index]

def find_failed_students(marks, rolls, pass_mark=40):
    failed_mark = np.any(marks < pass_mark, axis=1)
    return rolls[failed_mark]

def normalize_marks(marks):
    return (marks - marks.min()) / (marks.max() - marks.min())

def get_top_n_students(marks, rolls, n=10):
    total_marks = marks.sum(axis=1)
    sorted_indices = np.argsort(total_marks)[::-1]
    top_indices = sorted_indices[:n]

    return [(rolls[i], total_marks[i]) for i in top_indices]

def pass_percentage(marks, pass_mark=40):
    failed_mask = np.any(marks < pass_mark, axis=1)
    passed_count = np.sum(~failed_mask)
    total_students = marks.shape[0]

    return (passed_count / total_students) * 100

def subject_wise_failures(marks, subjects, pass_mark=40):
    failure_counts = {}

    for i, subject in enumerate(subjects):
        failure_counts[subject] = np.sum(marks[:, i] < pass_mark)

    return failure_counts



def show_menu():
    print("\n===== Student Performance Analyzer =====")
    print("1. Class Average")
    print("2. Subject-wise Average")
    print("3. Topper")
    print("4. Failed Students")
    print("5. Normalized Marks")
    print("6. Show All Details")
    print("7. Top 10 Rank List")
    print("8. Pass Percentage")
    print("9. Subject-wise Failure Count")
    print("0. Exit")


def main():
    rolls, marks = load_data("data.csv")

    while True:
        show_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            print("Class Average:", class_average(marks))

        elif choice == "2":
            print("Subject-wise Average:", subject_wise_average(marks))

        elif choice == "3":
            print("Topper Roll No:", find_topper(marks, rolls))

        elif choice == "4":
            print("Failed Students:", find_failed_students(marks, rolls))

        elif choice == "5":
            print("Normalized Marks:\n", normalize_marks(marks))

        elif choice == "6":
            print("\n--- All Details ---")
            print("Class Average:", class_average(marks))
            print("Subject-wise Average:", subject_wise_average(marks))
            print("Topper Roll No:", find_topper(marks, rolls))
            print("Failed Students:", find_failed_students(marks, rolls))
            print("Normalized Marks:\n", normalize_marks(marks))

        elif choice == "0":
            print("Exiting program...")
            break
        
        elif choice == "7":
            top_students = get_top_n_students(marks, rolls)
            print("\nTop 10 Students:")
            for rank, (roll, total) in enumerate(top_students, start=1):
                print(f"{rank}. Roll {roll} - Total Marks: {total}")

        elif choice == "8":
            print("Pass Percentage:", pass_percentage(marks), "%")

        elif choice == "9":
            subjects = ["Maths", "Physics", "Chemistry"]
            failures = subject_wise_failures(marks, subjects)
            print("Subject-wise Failure Count:")
            for sub, count in failures.items():
                print(sub, ":", count)

        else:
            print("Invalid choice. Try again.")



if __name__ == "__main__":
    main()
