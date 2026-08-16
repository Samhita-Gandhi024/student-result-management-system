def dashed_line():
    print("-"*50)
dashed_line()
print("STUDENT RESULT MANAGEMENT")
dashed_line()
print("Choose a number between 1 to 5")
print("1. Add Student")
print("2. View Student")
print("3. Update Student")
print("4. Delete Student")
print("5. Exit")
n=int(input("Enter your choice:"))
while n<=5:

    if n==1:
       def AddStudent():
           dashed_line()
           print("Add Student")
           dashed_line()
           fp=open("Student_file.txt","a")
           name=str(input("Enter student name:"))
           fp.write("Name:"+name+"\n")
           phy=int(input("Enter Physics marks:"))
           fp.write("Physics marks:"+str(phy)+"\n")
           chem=int(input("Enter Chemistry marks:"))
           fp.write("Chemistry marks:"+str(chem)+"\n")
           maths=int(input("Enter Maths marks:"))
           fp.write("Maths marks:"+str(maths)+"\n")
           fp.write("-"*50+"\n")
           fp.close()
           dashed_line()
           print("Student Added  Successfully")
           dashed_line()
       AddStudent()
    if n==2:
       def ViewStudent():
           dashed_line()
           print("View Student")
           dashed_line()
           fp=open("Student_file.txt","r")
           print(fp.read())
           fp.close()
           dashed_line()
           print("Student viewed Successfully")
           dashed_line()
       ViewStudent()
    if n==3:
       def UpdateStudent():
           dashed_line()
           print("Update Student")
           dashed_line()
           name=str(input("Enter student name:"))
           fp=open("Student_file.txt","r")
           lines=fp.readlines()
           found=False
           for index, line in enumerate(lines):
               if name in line:
                  found=True
                  print("Student Found!")
                  break
           if found==False:
               print("Student Not Found!")
           if found==True:
               fp=open("Student_file.txt","a")
               sub=str(input("Enter subject name which you want to update marks:"))
               if sub=="phy" or sub=="Physics" or sub=="physics" or sub=="Phy" or sub=="PHYSICS":
                  print("Current physics marks:")
                  print(lines[index+1])
                  phy=int(input("Enter new Physics marks:"))
                  lines[index+1]="Physics marks:"+str(phy)+"\n"
                  fp = open("Student_file.txt", "w")
                  fp.writelines(lines)
                  fp.close()

               if sub=="chem" or sub=="Chem" or sub=="Chemistry" or sub=="chemistry" or  sub=="CHEMISTRY":
                  print("Current chemistry marks:")
                  print(lines[index+2])
                  chem=int(input("Enter new Chemistry marks:"))
                  lines[index + 2] = "Chemistry marks:" + str(chem) + "\n"
                  fp = open("Student_file.txt", "w")
                  fp.writelines(lines)
                  fp.close()

               if sub=="maths" or sub=="Maths" or sub=="MATHS":
                  print("Current maths marks:")
                  print(lines[index+3])
                  maths=int(input("Enter new Maths marks:"))
                  lines[index + 3] = "Maths marks:" + str(maths) + "\n"
                  fp = open("Student_file.txt", "w")
                  fp.writelines(lines)
                  fp.close()
           dashed_line()
           print("Student Updated Successfully")
           dashed_line()
       UpdateStudent()

    if n==4:
       def DeleteStudent():
           dashed_line()
           print("Delete Student")
           dashed_line()
           print("Are you sure you want to delete this student and its details?")
           print("Yes or No?")
           c=str(input("Enter your choice:"))
           if c=="Yes" or c=="yes" or c=="YES" :
                name=str(input("Enter student name:"))
                fp=open("Student_file.txt","r")
                lines=fp.readlines()
                found=False
                for index, line in enumerate(lines):
                    if name in line:
                        found = True
                        print("Student Found!")
                        break
                if found == False:
                    print("Student Not Found!")
                if found==True:
                    fp=open("Student_file.txt","w")
                    lines.remove(lines[index])  #name
                    lines.remove(lines[index])  #phy
                    lines.remove(lines[index])  #chem
                    lines.remove(lines[index])  #maths
                    lines.remove(lines[index])  #separator
                    fp.writelines(lines)
                    fp.close()
                    dashed_line()
                    print("Student Deleted Successfully")
                    dashed_line()
       DeleteStudent()
    if n==5:
        def Exit():
            dashed_line()
            print("THANKYOU!")
            print("VISIT AGAIN")
            dashed_line()
        Exit()
        break

    n=int(input("Enter your choice:"))