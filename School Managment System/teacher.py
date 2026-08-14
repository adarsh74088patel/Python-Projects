# ==========================================================================
#                           Import JSON
import json

import webbrowser


from datetime import datetime
#===========================================================================

# ==========================================================================
#                       Loading Data form JSON
with open("Data/Students.json", "r") as file:
    student_data = json.load(file)

with open("Data/homework.json", "r") as file:
    homework_data = json.load(file)

with open("Data/attendance.json", "r") as file:
    attendance_data = json.load(file)

with open("Data/notice.json", "r") as file:
    notice_data = json.load(file)

with open("Data/fee.json", "r") as file:
    fee_data = json.load(file)

with open("Data/study_material.json", "r") as file:
    study_material = json.load(file)

with open("Data/exam_schedule.json", "r") as file:
    exam_data = json.load(file)

with open("Data/teachers.json", "r") as file:
    teachers_data = json.load(file)

with open("Data/teacher_timetable.json", "r") as file:
    timetable_data = json.load(file)

# ==========================================================================





login_phone_no = input("Enter Your Mobile Number : ")
login_password = input("Enter your password : ")

teacher_login = False

logged_in_teacher = None

for teacher in teachers_data["teachers"]:
    if login_phone_no == teacher["mobile"] and login_password == teacher["password"]:
        
        teacher_login = True

        logged_in_teacher = teacher

        print()
        print("============================================================")
        print(f"                    Login Sucessful")
        print("============================================================")

        break

if not teacher_login:
    print()
    print("============================================================")
    print(f"  Login Faild please Enter Correct Phone No. OR password")
    print("============================================================")


else:
    print()
    print("Teacher Menu")
    print()
    while True:
        print("1. My profile")
        print("2. My Classes")
        print("3. My Students")
        print("4. Upload Today's HomeWork")
        print("5. Mark Attendence")
        print("6. Upload Study Material")
        print("7. View Exam Sehedule")
        print("8. View Time Table")
        print("9. Send Notice")
        print("10 Change Password")
        print("11 LogOut")
        print()

        choose_menu = input("Choose the option : ")

        if(choose_menu == "1"):
            print("============================================================")
            print(f"                    My Profile")
            print("============================================================")

            print(f"Teacher ID              :               {teacher['teacher_id']}")
            print(f"Name                    :               {teacher['name']}")
            print(f"Date of Birth           :               {teacher['date_of_birth']}")
            print(f"Gender                  :               {teacher['gender']}")
            print(f"Phone Number            :               {teacher['mobile']}")
            print(f"Email                   :               {teacher['email']}")
            print(f"Address                 :               {teacher['address']}")
            print(f"Qualification           :               {teacher['qualification']}")
            print(f"Specialization          :               {teacher['specialization']}")
            print(f"Experiance              :               {teacher['experience']}")

            print()
            print("-"  * 95)




        if(choose_menu == "2"):
            print("============================================================")
            print(f"                    My Classes")
            print("============================================================")

            teacher_id = logged_in_teacher["teacher_id"]

            if teacher_id in timetable_data["teacher_timetable"]:

                teacher_timetable = timetable_data["teacher_timetable"][teacher_id]

                print()
                print(f"Teacher Name : {teacher_timetable['teacher_name']}")
                print(f"Teacher ID   : {teacher_timetable['teacher_id']}")
                print()

                print("=" * 120)

                for day, classes in teacher_timetable["timetable"].items():

                    print()
                    print(f"                         {day}")
                    print()

                    print("-" * 120)

                    print(
                        f"{'Bell':<10}"
                        f"{'Time':<25}"
                        f"{'Class':<15}"
                        f"{'Subject':<25}"
                        f"{'Room No.':<15}"
                    )

                    print("-" * 120)

                    for class_data in classes:

                        # Free period ko bhi show karna hai
                        if class_data["class"] == "Free":

                            print(
                                f"{class_data['bell']:<10}"
                                f"{class_data['start_time']} - {class_data['end_time']:<15}"
                                f"{'Free':<15}"
                                f"{'Free Period':<25}"
                                f"{'-':<15}"
                            )

                        else:

                            time = (
                                f"{class_data['start_time']} - "
                                f"{class_data['end_time']}"
                            )

                            print(
                                f"{class_data['bell']:<10}"
                                f"{time:<25}"
                                f"{class_data['class']:<15}"
                                f"{class_data['subject']:<25}"
                                f"{class_data['room_no']:<15}"
                            )

                    print("-" * 120)
                    print()

            else:

                print()
                print("Timetable not found for this teacher.")
                print()



        elif(choose_menu == "3"):
            print("============================================================")
            print(f"                    My Students")
            print("============================================================")

            if "class_teacher" in logged_in_teacher:

                class_teacher = logged_in_teacher['class_teacher']

                print()
                print (f"   Class teacher of        :           {class_teacher}th")
                print()

                found_student = False

                for student in student_data['Students']:
                    if student['class'] == class_teacher:

                        found_student = True

                        print()
                        print("-" * 160)
                        print()

                        print(
                            f"{'Name':<20}"
                            f"{'DOB':<20}"
                            f"{'Roll No.':<20}"
                            f"{'Mobile No.':<25}"
                            f"{'Address':<35}"
                            f"{'Username':<25}"
                            f"{'Status':<25}"
                              )

                        print("-" * 160)

                        print()
                        print(
                            f"{student['name']:<20}"
                            f"{student['DOB']:<20}"
                            f"{student['roll_no']:<20}"
                            f"{student['mobile']:<25}"
                            f"{student['address']:<35}"
                            f"{student['user_name']:<25}"
                            f"{student['status']:<25}"
                        )

                        print()
                        print("-" * 160)
                        print()

                else:
                    print()
                    print("===========================================================")
                    print(f"                Students Not Found")
                    print("===========================================================")
                    print()

        elif(choose_menu == "4"):
            print("============================================================")
            print(f"                Upload Today's Homework")
            print("============================================================")\

            selected_class = input("Enter Class : ")
            selected_subject = input("Enter Subject : ")
            print()
            homework_title = input("Enter Homework Title : ")
            homework_description = input("Enter the discription : ")

            today_date = datetime.now().strftime("%d/%m/%Y")

            if len(homework_data["homework"]) == 0:
                homework_id = "HW001"


            else:
                last_homework = homework_data["homework"][-1]
                last_id = last_homework["homework_id"]
                number = int(last_id[2:])
                homework_id = f"HW{number + 1:03d}"


            new_homework = {
                "homework_id": homework_id,
                "class": selected_class,
                "subject": selected_subject,
                "teacher": logged_in_teacher["name"],
                "title": homework_title,
                "description": homework_description,
                "date": today_date
            }

            homework_data["homework"].append(new_homework)

            with open("Data/homework.json", "w") as file:
                json.dump(homework_data,file,indent=4)

            print()
            print("============================================================")
            print("             Homework Uploaded Successfully")
            print("============================================================")
            print()


            

        

        elif(choose_menu == "5"):
            print("============================================================")
            print(f"                 Mark Attendence")
            print("============================================================")

        elif(choose_menu == "6"):
            print("============================================================")
            print(f"                 Upload Study Material")
            print("============================================================")

        elif(choose_menu == "7"):
            print("============================================================")
            print(f"                 View Exam Schedule")
            print("============================================================")

        elif(choose_menu == "8"):
            print("============================================================")
            print(f"                    View Time Table")
            print("============================================================")

        elif(choose_menu == "9"):
            print("============================================================")
            print(f"                    Send Notice")
            print("============================================================")

        elif(choose_menu == "10"):
            print("============================================================")
            print(f"                    Change password")
            print("============================================================")

        elif(choose_menu == "11"):
            print("============================================================")
            print(f"                        Logout")
            print("============================================================")

            break


        else:
            print("============================================================")
            print("============================================================")


