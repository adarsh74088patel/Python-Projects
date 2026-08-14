# ==========================================================================
#                       School Managment System
# ==========================================================================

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

# ==========================================================================




login_username = input("Enter Your Username. : ")
login_password = input("Enter Your password. : ")

login_sucessful = False

for student in student_data["Students"]:
    if(login_username == student["user_name"] and login_password == student["password"]):

        login_sucessful = True

        print()

        print("============================================================")
        print(f"                    Login Sucessful")
        print("============================================================")

        break

if not login_sucessful:
    print()

    print("============================================================")
    print(f"   Login Faild please Enter Correct Username OR password")
    print("============================================================")

else:
    print("Student Menu")
    print()
    print()
    while True:
        print("1. Today's HomeWork")
        print("2. Home Work History")
        print("3. Attendence")
        print("4. Notice")
        print("5. Study Meterials")
        print("6. Exam Schedule")
        print("7. Fee Detials")
        print("8. My Profile")
        print("9. Change Password")
        print("10. Logout")
        print()
        
        student_menu_choose = input("Choose the option : ")



        # =======================================================================
        #                       Todays Home Work
        # =======================================================================


        if(student_menu_choose == "1"):
            print("=========================================================================")
            print(f"                            Today's HomeWork")
            print("=========================================================================")
            print(
                f"{'Date':<15}"
                f"{'Subject':<15}"
                f"{'Teacher':<18}"
                f"{'Title':<25}"
            )

            today = datetime.now().strftime("%d/%m/%Y")


            for homework in homework_data["homework"]:
                if homework["class"] == student["class"] and homework["date"] == today:


                    print(
                        f"{homework['date']:<15}"
                        f"{homework['subject']:<15}"
                        f"{homework['teacher']:<18}"
                        f"{homework['title']:<25}"
                    )  
                    print()
                    print()     

        # ================================================================================
        #                                  Homework History
        # ================================================================================

        elif(student_menu_choose == "2"):
            print("=========================================================================")
            print(f"                           HomeWork History")
            print("=========================================================================")

            print(
                f"{'Date':<15}"
                f"{'Subject':<15}"
                f"{'Teacher':<18}"
                f"{'Title':<25}"
            )

            for homework in homework_data["homework"]:
                if homework["class"] == student["class"]:
                    print(
                        f"{homework['date']:<15}"
                        f"{homework['subject']:<15}"
                        f"{homework['teacher']:<18}"
                        f"{homework['title']:<25}"
                    )  
                    print()
                    print() 


        # ==============================================================================
        #                               Attendence
        # ==============================================================================



        elif(student_menu_choose == "3"):

            print("=========================================================================")
            print(f"                             Attendence")
            print("=========================================================================")
            print()

            print(f"Student ID   : {student['student_id']}")
            print(f"Student Name : {student['name']}")
            print()


            print("-" * 70)


            print(
                f"{'Date':<15}"
                f"{'Status':<15}"
                f"{'Teacher':<25}"
            )

            print("-" * 70)

            total_classes = 0
            present = 0
            absent = 0

            for attendance in attendance_data["attendance"]:
                if attendance["student_id"] == student["student_id"]:

                    total_classes += 1
                    if attendance["status"] == "Present":

                        present += 1

                    elif attendance["status"] == "Absent":
                        absent += 1
                    print(
                        f"{attendance['date']:<15}"
                        f"{attendance['status']:<15}"
                        f"{attendance['teacher_name']:<25}"
                    )

                    print("-" * 70)

            if total_classes > 0:
                attendance_percentage = (present / total_classes) * 100
                print()
                print(f"Total Classes          : {total_classes}")
                print(f"Present                : {present}")
                print(f"Absent                 : {absent}")
                print(f"Attendance Percentage  : {attendance_percentage:.2f}%")

                print()
                print("                 ATTENDANCE OVERVIEW")
                print("------------------------------------------------")

                present_bar = "█" * int(attendance_percentage / 5)
                absent_bar = "█" * int((100 - attendance_percentage) / 5)

                print(
                    f"Present : {present_bar} "
                    f"{attendance_percentage:.0f}%"
                )

                print(
                    f"Absent  : {absent_bar} "
                    f"{100 - attendance_percentage:.0f}%"
                )

                print("------------------------------------------------")

            else:

                print()
                print("No attendance records found.")

            print()



        elif(student_menu_choose == "4"):
            print("=========================================================================")
            print(f"                            Notice")
            print("=========================================================================")

            print(
                f"{'Date':<25}"
                f"{'Title':<30}"
                f"{'message':<35}"
            )

            print("-" * 110)

            for notice in notice_data["notices"]:

                print(
                    f"{notice["date"]:<25}"
                    f"{notice["title"]:<30}"
                    f"{notice["message"]:<35}"
                )



        elif(student_menu_choose == "5"):
            print("=========================================================================")
            print(f"                          Study Meterials")
            print("=========================================================================")

            for material in study_material["study_material"]:

                if material["class"] == student['class']:

                    print()
                    print(f"Class       :   {material['class']}")
                    print(f"Subject     :   {material['subject']}")
                    print(f"Teacher     :   {material['teacher_name']}")
                    print(f"Title       :   {material['title']}")
                    print(f"Date        :   {material['date']}")
                    print()
                    print(f"Discription :")
                    print(f"                {material['description']}")
                    print("Attachment")
                    for attachment in material["attachments"]:
                        print(          f"Type        : {attachment['type']}")
                        print(          f"Title       : {attachment['title']}")
                        print(          f"Link        : {attachment['link']}")
                        print()
                        print("-" * 70)

        elif(student_menu_choose == "6"):
            print("=========================================================================")
            print(f"                           Exam Schedule")
            print("=========================================================================")

            student_class = student["class"]


            if student_class in exam_data["exam_schedule"]:

                print()
                print(
                    f"{'Date':<15}"
                    f"{'Day':<20}"
                    f"{'Room No.':<15}"
                    f"{'Subject':<35}"
                    )
                print("-" * 90)
                for schedule in exam_data["exam_schedule"][student_class]:
                    print(
                        f"{schedule['date']:<15}"
                        f"{schedule['day']:<20}"
                        f"{schedule['room_no']:<15}"
                        f"{schedule['subject']:<35}"
                    )
                    print()
                    print()
            else:
                print()
                print("No exam schedule found for your class.")

        elif(student_menu_choose == "7"):
            print("=========================================================================")
            print(f"                           Fee Detials")
            print("=========================================================================")

            for fee in fee_data["fees"]:
                if fee["student_id"] == student["student_id"]:

                    print(f"Fee Detials         :           {fee["student_id"]}")
                    print(f"Name                :           {fee["student_name"]}")
                    print(f"Class               :           {fee["class"]}")
                    print(f"Total Fee           :           {fee["total_fee"]}")
                    print(f"Paid Fee            :           {fee["paid_fee"]}")
                    print(f"Pending Fee         :           {fee["pending_fee"]}")
                    print()
                    print()


            

        elif(student_menu_choose == "8"):

            print("=========================================================================")
            print(f"                             My Profile")
            print("=========================================================================")

            
            print(f"Student Id        :        {student['student_id']}")
            print(f"Student Name      :        {student['name']}")
            print(f"DOB               :        {student['DOB']}")
            print(f"Class             :        {student['class']}")
            print(f"Section           :        {student['section']}")
            print(f"Roll No.          :        {student['roll_no']}")
            print(f"Mobile No.        :        {student['mobile']}")
            print(f"Email             :        {student['email']}")
            print(f"Address           :        {student['address']}")
            print(f"UserName          :        {student['user_name']}")
            print()
            print()
        

        elif(student_menu_choose == "9"):
            print("=========================================================================")
            print(f"                             Change Password")
            print("=========================================================================")


            while True:

                change_password_old_password = input("Enter you old password : ")

                if student["password"] == change_password_old_password :

                    print()
                    change_password_new = input("Enter The new password : ")

                    student["password"] = change_password_new

                    with open("Data/Students.json", "w") as file:
                        json.dump(student_data, file, indent=4)

                    print("====================================================================")
                    print(f"           Password Has been changed Sucessfully ✅")
                    print("====================================================================")
                    print()

                    break

                else:
                    print()
                    print("Your Old passwordis wrong please Enter the right password.")

        elif(student_menu_choose == "10"):
            print("=========================================================================")
            print(f"                        We are login out")
            print("=========================================================================")

            break

        

        else:
            print("=========================================================================")
            print(f"                           Plese Enter a valid number")
            print("=========================================================================")

            


            

        



