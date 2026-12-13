import student
import result
import file_manager
import report

def main():
        while True:
                print("\n..............STUDENT MANAGEMENT...................")
                print("1.Add Student.")
                print("2.View All Students.")
                print("3.Search Student.")
                print("4.Update Student.")
                print("5.Delete Student.")
                print("6.Enter Marks.")
                print("7.Generate Result.")
                print("8.Generate Class Report.")
                print("9.Generate class Summary")
                print("10.Save Data.")
                print("11.Load Data.")
                print("0.Exit")

                try:
                        choice=int(input("Please Enter the Choice :"))
                        if choice<0 or choice>11:
                                print("Invalid Choice! Please choose a number between 0 and 11.")
                                continue
                except ValueError:
                        print("Invalid input! please enter number only.")
                        continue
    
                if choice==1:
                        student.run_add_student()  #call function           
                elif choice==2:
                        student.run_view_students() #call function
                elif choice==3:
                        student.run_search_student() #call function    
                elif choice==4:
                        student.run_update_student() #call function
                elif choice==5:
                        student.run_delete_student() #call function
                elif choice==6:
                        student.add_marks()#call function
                elif choice==7:
                        result.generate_result(student.student_db)#call  function
                        
                elif choice==8:
                        result.generate_class_report(student.student_db)#call function
                elif choice==9:
                        report.generate_summary(student.student_db)
                elif choice==10:
                        file_manager.save_data(student.student_db)
                elif choice==11:
                        student.student_db = file_manager.load_data()
                elif choice==0:
                        print("............THANK YOU..............")
                        break
               
if __name__=="__main__":
        main()      