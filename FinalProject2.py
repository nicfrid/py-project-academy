studentDict = {}

def readStudentFile() -> dict:
    global studentDict
    studentFile = open('students.csv', 'r')
    for line in studentFile:
        data = line[:-1].split(',')
        id = int(data[0])
        (firstName, lastName) = (data[1], data[2])
        gradesDict = {}
        for i in range(3, len(data), 2):
            gradesDict[data[i]] = int(data[i + 1])
        studentDict[id] = ((firstName, lastName), gradesDict)
    studentFile.close()
    return studentDict


def saveStudentFile(studentDict: dict) -> None:
    studentFile = open('students.csv', 'w')
    studentFile.write("")
    studentFile.close()
    studentLst = []
    for i in studentDict.items():
        student_id, name_and_subjects = i
        name, subjects = name_and_subjects
        fname, lname = name
        studentLst = [str(student_id), fname, lname]
        for j in subjects.items():
            sub_name, grade = j
            studentLst.append(sub_name)
            studentLst.append(str(grade))
        student_String = ",".join(studentLst)
        studentFile = open('students.csv', 'a')
        studentFile.write(student_String)
        studentFile.write("\n")
        studentFile.close()
        studentLst.clear()
    print("Students file saved successfully!")


def add_new_student() -> None:
    global studentDict
    courses = {}
    id = int(input("Enter student id: "))
    if id in studentDict:
        print("This student already exist.")
        return
    else:
        first_name = input("Enter first name: ")
        last_name = input("Enter last name: ")
        name = (first_name, last_name)
        studentDict[id] = (name, courses)
        print("Student added successfully!")


def updateGrade() -> None:
    global studentDict
    id = int(input("Enter student id: "))
    if id not in studentDict.keys():
        print("Student doesn't exist.")
        return
    else:
        grade = int(input("Enter grade: "))
        if grade < 0 or grade > 100:
            print("Invalid grade.")
            return
        else:
            course_name = input("Enter course name: ")
            course_in_courses = False
            (name, courses) = studentDict[id]
            keys_lst = list(courses.keys())
            for i in range(len(keys_lst)):
                if keys_lst[i].lower() != course_name.lower():
                    continue
                else:
                    courses[keys_lst[i]] = grade
                    course_in_courses = True
                    print("Grade updated successfully!")
                    break
            if not course_in_courses:
                courses[course_name] = grade
                print("A new course with the desired grade added successfully!")


def loadGrades() -> None:
    global studentDict
    grades_flie_name = input("Enter file name: ")
    grades_file = open(grades_flie_name, "r")
    for line in grades_file:
        subject_in_dict = False
        data = line[:-1].split(',')
        id = int(data[0])
        (subject, grade) = (data[1], int(data[2]))
        name, courses = studentDict[id]
        keys_lst = list(courses.keys())
        for i in range(len(keys_lst)):
            if keys_lst[i].lower() != subject.lower():
                continue
            else:
                courses[keys_lst[i]] = grade
                subject_in_dict = True
                break
        if not subject_in_dict:
            courses[subject] = grade
    print("All Grades updated successfully!")
    grades_file.close()


def generateStudentReport() -> None:
    global studentDict
    id = int(input("Enter student id: "))
    if id not in studentDict.keys():
        print("Student doesn't exist.")
        return
    else:
        sum = 0
        number_of_subjects = 0
        name, courses = studentDict[id]
        for key, value in courses.items():
            sum += value
            number_of_subjects += 1
            print(key, value)
        print(f"Grades average is {round((sum / number_of_subjects),2)}")


def generateCourseReport() -> None:
    global studentDict
    course_exist = False
    sum = 0
    number_of_students = 0
    course_name = input("Enter course name: ")
    for id in studentDict.keys():
        name, course = studentDict[id]
        fname, lname = name
        if course_name in course.keys():
            course_exist = True
            sum += int(course[course_name])
            number_of_students += 1
            print(f"{fname} {lname} {course[course_name]}")
    if not course_exist:
        print("Course doesn't exist.")
        return
    print(f"Students average is {round((sum / number_of_students),2)}")


def menu() -> None:
    choice = int(input("Hello! choose an option:\n1.Add new student\n"
                       "2.Update grade to a student\n3.Load grades\n4.Load student report\n5.Load course report\n"
                       "6.Exit\n"))
    not_exit = True
    while not_exit:
        if choice < 1 or choice > 6:
            print("Invalid choice,try again")
            choice = int(input("choose an option:\n1.Add new student\n"
                               "2.Update grade to a student\n3.Load grades\n4.Load student report\n5.Load course report\n"
                               "6.Exit\n"))
        else:
            if choice == 1:
                add_new_student()
                choice = int(input("choose an option:\n1.Add new student\n"
                                   "2.Update grade to a student\n3.Load grades\n4.Load student report\n5.Load course report\n"
                                   "6.Exit\n"))
            if choice == 2:
                updateGrade()
                choice = int(input("choose an option:\n1.Add new student\n"
                                   "2.Update grade to a student\n3.Load grades\n4.Load student report\n5.Load course report\n"
                                   "6.Exit\n"))
            if choice == 3:
                loadGrades()
                choice = int(input("choose an option:\n1.Add new student\n"
                                   "2.Update grade to a student\n3.Load grades\n4.Load student report\n5.Load course report\n"
                                   "6.Exit\n"))
            if choice == 4:
                generateStudentReport()
                choice = int(input("choose an option:\n1.Add new student\n"
                                   "2.Update grade to a student\n3.Load grades\n4.Load student report\n5.Load course report\n"
                                   "6.Exit\n"))
            if choice == 5:
                generateCourseReport()
                choice = int(input("choose an option:\n1.Add new student\n"
                                   "2.Update grade to a student\n3.Load grades\n4.Load student report\n5.Load course report\n"
                                   "6.Exit\n"))
            if choice == 6:
                not_exit == False
                break


def main() -> None:
    readStudentFile()
    menu()
    saveStudentFile(studentDict)

main()

