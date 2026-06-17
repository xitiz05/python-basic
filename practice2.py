# student={
#   0: {
#       'name': 'Ram',
#       'roll_number': '101',
#       'marks': [80, 90, 85],
#       'total_marks': 255
#      },
#   1: {
#       'name': 'Sita',
#       'roll_number': '102',
#       'marks': [75, 88, 92],
#       'total_marks': 255
#      }
# }
# # print(student)
# # print(student[0])
# # for i in student: 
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
create a nested dictionary containing student_group which contains another dictionary of name, rollnumber,marks of each subject.
give rollnumber of student with maximum marks. user roll number as key and check for duplicated roll number
'''

# student_group={}
# n=int(input("How many students? "))
# for i in range(n):
#     student={}
#     student['name']=input('Enter student name: ')
#     while True:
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

# def add(*data):
#     print('sum of numbers is ',sum(data))
# add(4,2,3)
   
# def info(name,**data):
#     # print('name of student is: ',name)
#     # print('mobile and address is: ',data)
#     for i in data.items():
#         print(i,info[i])
# info('kshitiz',mobile=9801123055,address='ktm',proffession='data engineer')

'''
take student and marks from user, make a dictionary, and give total marks
'''
# student_record={}
# n=int(input('How many Students '))
# for i in range(n):
#     student={}
#     student['name']=input('Enter Student name ')
    

#     marks=[]
#     total_marks=0
#     total_subject=int(input('How many Subject? '))
#     for j in range(total_subject):
#         while True:
#             individual_marks=int(input('enter marks of subject: '))
#             if individual_marks>=0:
#                 marks.append(individual_marks)
#                 total_marks+=individual_marks
#                 break
#             else:
#                 print('Invalid marks, please enter again ')
#     student['marks']=marks
#     student['total marks']=total_marks
#     student_record[i]=student
# print(student_record)

# topper=None
# max_marks=0
# for student in student_record.values():
#     if student['total marks']>max_marks:
#         max_marks=student['total marks']
#         topper=student
# print(f'topper student is {topper['name']} with highest marks {topper['total marks']}')

# lst=[5,9,4,6]
# def calc(lst):
#     even=0
#     odd=0
#     for i in lst:
#         if i%2==0:
#             even+=1
#         else:
#             odd+=1
#     print('even num',even)
#     print('odd num',odd)
# calc(lst)

# def add(a,b):
#     result=a+b
#     print(result)
# x=int(input('enter a '))
# y=int(input('enter b' ))
# add(x,y)

# def add(a,b):
#     return a+b
# x=int(input('enter a '))
# y=int(input('enter b' ))
  
# print('the result is ',add(x,y))

# def add(a,b):
#     return a+b
# def mul(a,b):
#     return a*b
# def sub(a,b):
#     return(a-b)

# x=int(input('first  '))
# y=int(input('second  '))


# while True:
#     choice=int(input('''
#       enter choice:
#       1.add
#       2.multiply
#       3.subtract
#       4.exit'''
      
#       ))

#     if choice==1:
#         print('result: ',add(x,y))
#     elif choice==2:
#         print('result: ',mul(x,y))
#     elif choice==3:
#         print('result: ',sub(x,y))
#     elif choice==4:
#         print('exiting... ')
#         break
#     else:
#         print('invalid choice')


# def calc():
#     a=int(input('enter a number '))
    
#     if a%2==0:
#         return 'even'
#     else:
#         return 'odd'
# print('final result',calc())

# f=open('E:/demofile.txt','r')
# content=f.read()
# print(content)
# f.close

# with open('E:/demofile.txt','r') as f:
#     content=f.read()
#     content='Hi'+content[5:68]+'Bad Luck!'
#     print(content)

# with open('C:/Users/ASUS/Pictures/Screenshots/demofile.txt','r') as f:#file is opened
#     value=f.readlines()
#     print(value)
#     value = [value.strip() for value in f.readlines()]
#     output=[data.strip('\n') for data in value]#changing \n
#     print(output)


# def info(name,**data):
#     print(name)
#     for i,j in data.items():
#         print(i,j)
# info('kshitiz','kathmandu',9801129055)

# square =lambda x:x**2
# print(square(5))

# add=lambda x,y:x+y
# print(add(4,7))

# def add(a,b):
#     return a+b
# print(add(6,3))

# add =lambda a,b:a+b
# print(add(10,20))
    

# square=lambda x:x**2
# print(square(5))

# def calc():
#     x=int(input('give a number '))
#     if x%2==0:
#         return 'the number is even'
    
#     return 'the number is odd'
# print(calc())

# calc=lambda a:'the number is even' if a%2==0 else 'odd'
# print(calc(6))

# words=['apple','cat','banana']
# words.sort(key=len)
# print(words)

# num=[5,99,63,2,3]
# num.sort()
# print(num)

# students = [
#     ("Ram", 80),
#     ("Shyam", 65),
#     ("Hari", 90)
# ]
# students.sort(key=lambda x:x[1])
# print(students)

import pandas as pd
import numpy as np

df = pd.DataFrame({
    'Age': [12, 18, 25, 15, 40]
})

df['Category'] = np.where(df['Age'] >= 18, 'Adult', 'Minor')

print(df)



    





