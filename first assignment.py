# Student data
students = [
    ("Okezie Evans", [75, 80, 70, 85]),
    ("Boniface Victor", [60, 65, 68, 70]),
    ("John Peace", [60, 55, 65, 58]),
    ("Godwin David", [45, 50, 40, 48]),
    ("Victor Barnabas", [40, 35, 42, 30])
]

# Function to calculate average score
def calculate_average(scores_list):
    total = 0

    for score in scores_list:
        total = total + score

    average = total / len(scores_list)

    return average


# Function to get grade and remark
def get_grade(average):
    if average >= 70:
        return "A - Excellent, You did it!"
    elif average >= 60:
        return "B - Very Good, Keep it up!"
    elif average >= 50:
        return "C - Good, Better next time! "
    elif average >= 45:
        return "D - Fair, Try harder!"
    else:
        return "F - Fail, Try again!"


# Function to rank students
def rank_students(student_data):

    ranked_list = []

    # Calculate average and grade for each student
    for student in student_data:
        name = student[0]
        scores = student[1]

        average = calculate_average(scores)
        grade = get_grade(average)

        ranked_list.append([name, average, grade])

    # Sort by average score (highest to lowest)
    for i in range(len(ranked_list)):
        for j in range(i + 1, len(ranked_list)):
            if ranked_list[j][1] > ranked_list[i][1]:
                temp = ranked_list[i]
                ranked_list[i] = ranked_list[j]
                ranked_list[j] = temp

    # Print ranked table
    print("STUDENT PERFORMANCE RANKING")
    print("")
    print(f"{'Position':<15} {'Name':<25} {'Average':<15} {'Grade'}")
    print("_" * 85)
    print("")


    for i in range(len(ranked_list)):
        print(
            f"{i + 1:<15}"
            f"{ranked_list[i][0]:<25}"
            f"{round(ranked_list[i][1], 2):<15}"
            f"{ranked_list[i][2]}"
        )

# Call the ranking function
rank_students(students)