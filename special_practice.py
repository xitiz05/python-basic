


'''
use while loop and exit only if user agree=yes
'''
# answer=''
# while answer!='yes':
#     answer=input('do you want to exit yes/no? ')
# print('thank you, exiting loop...')

'''
use while True and exit only if user agree=yes
'''
#for while True no need initaialization
# while True:
#     answer=input('do you want to exit yes/no? ')
#     if answer=='yes':
#         print('thank you, exiting loop...')
#         break

'''
Logic for placing code inside or outside while True

Ask yourself:
"Which data needs validation and may need to be entered repeatedly?"

Put INSIDE while True
Data that may be invalid and must be re-entered:
while True:
    mobile = input(...)
    if valid:
        break
while True:
    roll_number = input(...)
    if unique:
        break
        
Put OUTSIDE while True
Data that doesn't need repeated validation:
student['name'] = input(...)
Because there's no rule in your code checking whether the name is valid.

take user input sum all user input,  if 0 eneterd by user then exit, skip 50 in sum
'''
# sum=0
# while True:

#     x=(int(input('enter a numbers for adding ')))
#     if x==50:
#         continue
#     elif x==0:
#         break
#     sum+=x
# print('sum is ',sum)

# student={}
# student['name']='kshitiz'
# print(student)
# print(student['name'])
# print(student.get('name'))
# print('name' in student)
# print(student.keys())
# for i in student:
#     print(i,student[i])
# student['age']=32
# student['city']='kathmandu'
# print(student)
# del student['age']
# print(student)

'''ask 2 mobile number and mention invalid if invalid
method1
'''
# student={}
# mobile=[]
# for i in range(2):
#     while True:
#         mobile_number=input('what is mobile number')
#         if len(mobile_number)!=10 and mobile_number.isdigit():
#             print('Mobile number is invalid, enter correct one ')
#         else:
#             mobile.append(mobile_number)
#             break
# student['mobilenumber']=mobile
# print(student)
'''ask 2 mobile number and mention invalid if invalid
method2
'''
# student={}
# mobile=[]
# for i in range(2):
#     while True:
#             mobile_number=input('what is mobile number')
#             if len(mobile_number)==10 and mobile_number.isdigit():
#                 mobile.append(mobile_number)
#                 break    
#             else:
#                 print('Mobile number is invalid, enter correct one ')
# student['mobilenumber']=mobile
# print(student)

'''
for two student take marks of each subject, total marks and output topper among two students
'''
# student_record={}
# students_total_marks = []
# for i in range(2):
#     student={}
#     student['name']=input('enter student name')


#     total_marks = 0
#     individual_marks = []

#     for j in range(2):

#         while True:
#             marknumber = int(input('Enter marks of each subject: '))

#             if marknumber >= 0:
#                 individual_marks.append(marknumber)
#                 total_marks += marknumber
#                 break
#             else:
#                 print('Mark number is invalid, provide the correct one')
    
#     print("\nStudent", i+1)
#     print("Marks list:", individual_marks)
#     print("Total marks:", total_marks)

   
#     student['marks']=individual_marks
#     student['totalmarks']=total_marks
#     students_total_marks.append(total_marks)
#     student_record[i]=student
    
# max_marks = 0
# topper = None

# for student in student_record.values():

#     if student['totalmarks'] > max_marks:
#         max_marks = student['totalmarks']
#         topper = student

# print("Maximum marks:", max_marks)
# print("Topper:", topper['name'])
# print(student_record)

'''
create a nested dictionary containing student_group which contains another dictionary of name, rollnumber,marks of each subject, 
'''

# student_group={}
# n=int(input("How many students? "))
# for i in range(n):
#     student={}
#     student['name']=input('Enter student name: ')
#     student['roll_number']=input('Enter student roll number: ')

#     mobile=[]
#     num=int(input('How many mobile number'))
#     for k in range(num):
#         while True:
#             mobile_number=input('Enter a mobile number: ')
#             if len(mobile_number)==10 and mobile_number.isdigit():
#                 mobile.append(mobile_number)
#                 break
#             else:
#                 print('Enter valid mobile number: ')
#     student['mobilenumber']=mobile   
#     total_subject=int(input('How many subject? '))
#     total_marks=0
#     individual_marks=[]
#     for j in range(total_subject):
#         while True:
#             marknumber=int(input('Enter marks of each subject: '))
#             if marknumber>0:
#                 individual_marks.append(marknumber)
#                 total_marks+=marknumber
#                 break
#             else:
#                 print('mark number is invalid, provide the correct one ')
#     student['marks']=individual_marks
#     student['total_marks']=total_marks
#     # student_group[i]=student
#     student_group[student['roll_number']] = student
# print(student_group)

'''
create a nested dictionary containing student_group which contains another dictionary of name, rollnumber,marks of each subject.
give rollnumber of student with maximum marks
'''

# student_group={}
# n=int(input("How many students? "))
# for i in range(n):
#     student={}
#     student['name']=input('Enter student name: ')
#     student['roll_number']=input('Enter student roll number: ')

#     mobile=[]
#     num=int(input('How many mobile number'))
#     for k in range(num):
#         while True:
#             mobile_number=input('Enter a mobile number: ')
#             if len(mobile_number)==10 and mobile_number.isdigit():
#                 mobile.append(mobile_number)
#                 break
#             else:
#                 print('Enter valid mobile number: ')
#     student['mobilenumber']=mobile   
#     total_subject=int(input('How many subject? '))
#     total_marks=0
#     individual_marks=[]
#     for j in range(total_subject):
#         while True:
#             marknumber=int(input('Enter marks of each subject: '))
#             if marknumber>0:
#                 individual_marks.append(marknumber)
#                 total_marks+=marknumber
#                 break
#             else:
#                 print('mark number is invalid, provide the correct one ')
        
#     student['marks']=individual_marks
#     student['total_marks']=total_marks
#     student_group[i]=student
#     # student_group[student['roll_number']] = student
# print(student_group)
# max_marks = 0
# topper = None
# for student in student_group.values():

#     if student['total_marks']> max_marks:
#         max_marks = student['total_marks']
#         topper = student

# print("Maximum marks:", max_marks)
# print("Topper with maximum total marks", topper['name'])
# passrint(f'From the result of this examination, Student: {topper['name']} of roll number: {topper['roll_number']} had achieved first position with total marks: {student['total_marks']} ')
# print(student_group)


'''
create a nested dictionary containing student_group which contains another dictionary of name, rollnumber,marks of each subject.
give rollnumber of student with maximum marks. user roll number as key and check for duplicated roll number
'''

# student_group={}
# n=int(input("How many students? "))
# for i in range(n):
#     student={}
    
#     while True:
#         student['name']=input('Enter student name: ')
#         roll_number = input('Enter student roll number: ')

#         if roll_number in student_group:
#             print("Roll number already exists. Try again.")
#         else:
#             student['roll_number'] = roll_number
#             break

#     mobile=[]
#     num=int(input('How many mobile number'))
#     for k in range(num):
#         while True:
#             mobile_number=input('Enter a mobile number: ')
#             if len(mobile_number)==10 and mobile_number.isdigit():
#                 mobile.append(mobile_number)
#                 break
#             else:
#                 print('Enter valid mobile number: ')
#     student['mobilenumber']=mobile   
#     total_subject=int(input('How many subject? '))
#     total_marks=0
#     individual_marks=[]
#     for j in range(total_subject):
#         while True:
#             marknumber=int(input('Enter marks of each subject: '))
#             if marknumber>0:
#                 individual_marks.append(marknumber)
#                 total_marks+=marknumber
#                 break
#             else:
#                 print('mark number is invalid, provide the correct one ')
        
#     student['marks']=individual_marks
#     student['total_marks']=total_marks
#     # student_group[i]=student
#     student_group[student['roll_number']] = student

# max_marks = 0
# topper = None
# for student in student_group.values():

#     if student['total_marks']> max_marks:
#         max_marks = student['total_marks']
#         topper = student

# print("Maximum marks:", max_marks)
# print("Topper with maximum total marks", topper['name'])
# print(f'From the result of this examination, Student: {topper['name']} of roll number: {topper['roll_number']} had achieved first position with total marks: {student['total_marks']} ')
# print(student_group)

'''
take numbers from user and ask option for add multiply exit using function
'''
# def add(a,b):
#     return (a+b)
# def multiply(a,b):
#     return (a*b)

# num1=int(input('enter first number: '))
# num2=int(input('enter second number: '))
# while True:
#     choice=int(input('''enter choice: 
#                 1. for add, 
#                 2 for mulitply
#                 3 for exit
#                      '''
#                      ))
#     if choice==1:
#         print('additon of 2 numbers are: ',add(num1,num2))
#     elif choice==2:
#         print('multiplication of 2 numbers are: ',multiply(num1,num2))
#     elif choice==3:
#         print('Exiting...')
#         break
#     else:
#         print('Invalid option  ')




   

    




    