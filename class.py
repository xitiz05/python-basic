# x='hello world'
# print(type(x))
# y=20
# print(type(y))
# z=20.5
# print(type(z))
# a=1j
# print(type(a))
# b=['apple','banana','cherry',7,2,1j]
# print(type(b))
# c=range(6)
# print(type(c))
# d={'name':'John','age':26}
# print(type(d))
# e={'apple','banana','cherry'}
# print(type(e))
# f=frozenset({'apple','banana','cherry'})
# g=True
# print(type(g))

# num1=int(input("Enter a integer"))
# num2=float(input('Enter a float'))
# num3=input('enter random num')
# print(type(num3))
#typecasting
# num=10
# value=str(num)
# # print(value)
# # print(type(value))

# # #float>int
# # num=10.5
# # value=int(num)
# # print(value)
# # print(type(value))

# # #float>string
# # num=10.5
# # value=str(num)
# # print(value)
# # print(type(value))

# #strint>float
# num="10.2"
# value=float(num)
# print(value)
# print(type(value))

# # method 4 using if-elif-else

# num=int(input('enter the number:'))
# if num==20:
#     print('the number is 20')
# elif num==30:
#     print('the number is 30')
# elif num==40:
#     print('the number is 40')
# else:
#     print('the number is neither 20 nor 30 nor 40')

# question1: teke user input and check if number is odd or even
# question2: take user input and check if number id positive or negative or zero
# question 3: take user input and check if user input string has vowel character in it or not
# question4: take three numbers from user and print the highest among three

# answer1
# num=int(input('enter a number: '))
# if num%2==0:
#     print("the given number is even")
# else:
#     print('the given number is odd')

# answer2
# num=float(input('enter a number: '))
# if num==0:
#     print("the number is zero")
# elif num>0:
#     print("the number is positive")
# else:
#     print('the number is negative')

# answer3
# char=str(input("enter a character: "))


# if char=='a' or char=='e' or char=='i' or char=='o' or char=='u':
#     print("the charcter is vowel")


# else:
#     print("the charcter is not vowel")

# answer 4
# x=int(input('enter first number'))
# y=int(input('enter scond number'))
# z=int(input('enter third number'))
# # print('the highest number is', max(x,y,z))
# if x>=y and x>=z:
#     print('the highest number is',x)
# elif y>=x and y>=z:
#     print('the highest number is',y)
# else:
#     print('the highest number is',z)

# question5: give option to the user ie +,-,*,/ if user enter any symbol perfor airthemaetic operation based on that for 2 numbers
# x=int(input('enter first number '))
# y=int(input('enter second number '))
# s=str(input("enter symbol of airthematic opearation "))
# if s=='+':
#     print('the addition of 2 numbers is ',x+y)
# elif s=='-':
#     print('the subtraction of 2 numbers is ',x-y)
# elif s=='*':
#     print('the multiplication of 2 numbers is ',x*y)
# elif s=='/':
#     print('the divisioin of 2 numbers ',x/y)
# else:
#     print('the symbol is invalid')

# question 7: take user input in farhenheit or celsuis and convert to vice versa
# t=float(input("enter a temperature "))
# deg=str(input('enter the measurment type F for Farhenheit and C for Celsuis '))
# if deg=='F' or deg=='f':
#     print('the temperature in Celcius is ', ((t* 9)/5 + 32))
# elif deg=='C' or deg=='c':
#     print('the temperature in Farhenheit is ',((t-32)*5/9))
# else:
#     print('the temperature symbol is mistaken')

# create a grade system. take user input and determine A+.+,A,B+,B
# for A+ greater than 90
# for A greater than 80
# for B+ greater than 70
# for B greater than 60
# for C greater than 50
# else failed

# marks=int(input("enter marks of student "))
# if marks>=90:
#     print('the student grade is A+')
# elif marks>=80:
#     print('the student grade is A')
# elif marks>=70:
#     print('the student grade is B+')
# elif marks>=60:
#     print('the student grade is B')
# elif marks>=50:
#     print('the student grade is C')
# else:
#     print('the student grade is Failed')

# question7 take user input and check if number is divisible by 5 and 11.
# x=int(input('enter the number'))
# if x%5==0:
#     print('the number is divisible by 5')
# elif x%11==0:
#     print('the number is divisible by 11')
# else:
#     print('the number is not divisible by 5 and 11')

# x=float(input('enter a number'))
# if x>0 and x<10:
#     print('x is positive single digit')
# elif x>=10:
#     print('x is positive but not a single digit')
# else:
#     print('x is not a positive number')

# value=input('enter a number or character')
# print(type(value))

# if value.isdigit():
#     value=int(value)
#     print('converted to number')
# elif '.' in value:
#     value=float(value)
#     print('it is float number')
# else:
#     print('converted to string')

# for i in range(10):
#     print('hello world')
#     print(i)
# even=0  
# odd=0
# for i in range(10):
#     if i%2==0:
#         even=i+even
#     else:
#         odd=i+odd

# print('even number sum is: ',even)
# print('odd number sum is: ',odd)
# print('even numbers: ')
# for i in range(0,10,2):
#     print(i)
# print('odd numbers ')
# for i in range(1,10,2):
#     print(i)
# print('negative even numbers')
# for i in range(-1,-10,-2):
#     print(i)
# print('negative odd numbers')
# for i in range(0,-10,-2):
#     print(i)
#using while loop give sum of even number and odd number from 0 to 10
# even=0
# odd=0
# i=0
# while i<10:  
     
#     if i%2==0:
#         even=i+even
#         print('even digit ',i)   
#     else:
#         odd=i+odd #odd=1,3
#         print('odd digit ',i)
#     i+=1
# print('sum of even number ',even)
# print('sum of odd number ',odd)
#take user input sum all user input,  if 0 eneterd by user then exit, skip 50 in sum
# sum=0
# while True:

#     x=(int(input('enter a numbers for adding ')))
#     if x==50:
#         continue
#     elif x==0:
#         break
#     sum+=x
# print('sum is ',sum)

# n1=int(input('enter first number '))
# n2=int(input('enter second number '))
# while True:
#     calc=int(input('''enter your choice: 
#       1. addition, 
#       2.subtraction, 
#       3.division, 
#       4.mulitplication 
#       5.exit
               
#         '''))
    
#     if calc==5:
#         print('exiting')
#         break

#     if calc==1:
#         print('result is: 'n1+n2)
#     elif calc==2:
#         print('result is: 'n1-n2)
#     elif calc==3:
#         print('result is: 'n1+n2)
#     elif calc==4:
#         print('result is: 'n1+n2)
    
# print(result)

# r=int(input('enter number of rows '))
# c=int(input('enter number of column '))
# s=input('enter symbol ')
# for i in range(r):
#     for j in range(c):
#         print(s,end='')
#     print()

# for i in range(5):
#     for j in range(5):
#         print(i,end='')
#     print()

# for i in range(5):
#     for j in range(5):
#         print(j,end='')
#     print()


# for i in range(5):
#     for j in range(3):
#         print(i,j)
    
# for r in range(6):
#     for c in range(r):
#         print(c+1,end='')
#     print()
              
# question2
# 1
# 12
# 123
# 1234
# 12345
# 1234
# 123
# 12
# 1
# for r in range(6):
#     for c in range(r):
#         print(c+1,end="")
#     print()
# for r in range(6,0,-1):
#     for c in range(r):
#         print(c+1,end='')
#     print()

# question3
# 54321
# 5432
# 543
# 54
# 5
# for i in range(5):
#     for j in range(5,i,-1):
#         print(j,end='')
#     print()
# i=5
# while i<0:
#     print(i)

# char=str(input('enter a character '))
# palindrome=True
# print(len(char))
# i=0
# j=len(char)-1
# print(char[j])

# while i<=j:
#     if char[i]!=char[j]:
#         palindrome=False
#         break
#     i+=1
#     j-=1
    
# if palindrome==True:
#     print('the given charcter is palindrome')  
# else:
#     print('the given charcter is not palindrome')  
        
# s='Hello'
# s='h'+s[1:]+' python'
# s=s+' python'
# print(s.replace('python','world'))
# print(s)
# s=s.replace('python','world')
# print(s)
# s=s.upper()
# print(s)
# s= '#####!#####Hello python####A###'
# s=s.strip('#')
# print(s)
# s= '#####!#####Hello python####A###'
# print(s.strip('#A!'))
# s='Hello,python'
# value=s.split(',')
# print(value)

# s='Hello-python'
# value=s.split('-')
# print(value)

# s='Hello-##python'
# value=s.split('-#')
# print(value)

# value=['hello','world']
# s='#'.join(value)
# print(s)

# num1=int(input('enter first number '))
# num2=int(input('enter second number '))
# result=num1+num2
# print(f'result of {num1} and {num2} :result')

# question1: give answer 'Hello World' out of s
# s='#$%#$%#$%#$%#$@HELLOWORLD@#$@#%$%#@#'
# s=s.strip('#$%@')
# s=s.title()
# s=s.replace('Hellow','Hello W')
#combine method
# s=s.strip('@#$%').title().replace('Hellow','Hello W')
# print(s)


# question2
# given_template='#######hello#world########'
# question='HELLO WORLD'
# answer='question should be converted to given_template if there are 5 # in right, question should also have same'

# num=[1,2,3,4,5] #print 3
# fruit=['apple','banana','cherry']# print banana cherry
# mix=[10,'hello',True,3.14]   #print True

# print(num[2])
# print(fruit[1:3])
# print(mix[2])
# num=[1,400,3,200]
# #add
# num.append(100)#at the end
# num.insert(1,400)
# #remove
# fruit=['apple','apple','banana','cherry']
# fruit.remove('apple')
# fruit.pop(1)
# del fruit
# del fruit(1)
# fruit.clear() #fruit=[]
# #update
# fruit[2]='orange'

'''question
create the system to add,update,delete elements from list of fruits
fruit=[]
1.add
2.update
3.delete
4.view
5.exit
'''
# fruit=[]
# while True:
#     name=str(input('which fruit do you want '))
#     option=int(input('enter option 1 for add, 2 for update, 3 for delete, 4 for view, 5 for exit'))
#     if option==1:
#         fruit.append(name)
#         print(fruit)
#     elif option==2:
#         index = int(input('Enter index to update: '))
#         name = input('Enter new fruit name: ')
#         fruit[index] = name
#     elif option==3:
#         fruit.remove(name)
#         print(fruit)
#     elif option==4:
#         print(fruit)
#     elif option==5:
#         print('exiting')
#         break
# print('your final selection is ',fruit)
'''
question1:
fruits=['Apple','apple','banana','orange','grapes','pine']
result=['banana','orange','grapes','pine']
take user input to remove the items if duplicate is found remove both

question2:
fruits=['apple','apple','banana','orange','grapes','pine','banana','banana']
result=['apple','banana','orange','grapes','pine']
remove only duplicate and make fruit list unique, dont use set

questio3:
fruits=['apple','ball','ct','dog','fts','ht']
result=['ct','fts','ht']
remove fruits which have vowel count in it
'''

#nested
# matrix=[
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]
#sum of numbers from 1 to 9  in matrix, and sum of diagonal 1,5,9, and sum of cross diagonal 3,5,7

# sum=0
# for x in matrix:
#     for i in x:
#         # print(i)
#         sum=sum+i
# print('sum is',sum)

# diagonal=0

# j=len(matrix)
# i=0
# while i<j:
#     diagonal=diagonal+matrix[i][i]
#     i+=1
# print('diagonal sum',diagonal)
#cross diagonal sum
# matrix=[
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]
# crossdaigonal=0
# print(len(matrix))
# i=0
# j=len(matrix)-1
# while i<len(matrix):
#     crossdaigonal=crossdaigonal+matrix[i][j]
#     i+=1
#     j-=1
# print('crosdiagonal sum: ',crossdaigonal)
'''question3:
item=['apple','ball','ct','dog','fts','ht']
result=['ct','fts','ht']
remove items which have vowel count in it
'''
# item=['apple','ball','ct','dog','fts','ht']
# result=[]

# for i in item:
#     if i not in 'aeiou':
#         result.append(i)
# print(result)

# fruits.append(apple)
# fruits.append(orrange)
# print(fruits)
# students = []
# loop = int(input('Enter number of students: '))
# for i in range(loop):
#     student = {}
#     student['name'] = input('\nEnter student name: ')
#     student['address'] = input('Enter student address: ')

#     # ---------- MARKS ----------
#     marks = []
#     total_subject = int(input('How many subjects? '))
#     j = 0
#     total_marks = 0
#     while j < total_subject:
#         marknumber = int(input('Enter marks: '))
#         if marknumber < 0:
#             print('Invalid marks, try again')
#             continue
#         else:
#             marks.append(marknumber)
#             total_marks += marknumber
#             j += 1
#     student['marks'] = marks
#     student['total_marks'] = total_marks

#     # ---------- CONTACT ----------
#     contact = []
#     count = int(input('How many mobile numbers? '))

#     k = 0
#     while k < count:
#         contact_number = input('Enter contact number: ')
#         if len(contact_number) != 10 or not contact_number.isdigit():
#             print('Invalid contact number, try again')
#             continue
#         else:
#             contact.append(contact_number)
#             k += 1
#     student['contact'] = contact

#     # add student to list
#     students.append(student)

# # ---------- FINAL OUTPUT ----------
# print("\n===== STUDENT DATABASE =====\n")

# for s in students:
#     print(s)
# student = {}
# count=0
# marks=[]
# # marknumber=[]
# while count<2:
#     marknumber=int(input('enter mark of esch subject '))
#     marks.append(marknumber)
#     count+=1
# print(marks)
# student['marks']=marks
# # print(student)
# for i in student:
#     print(student[i])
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
# '''ask 2 mobile number and mention invalid if invalid
# method2
# '''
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
        
        






#     student['marknumber'] = int(input('Enter marks of each subject: '))
#     print(student)
#     count+=1
# print(student)

# create a function for add and subtract

# def add(a,b):
#     sum=a+b
#     return sum
# addition_result=add(6,3)

# def multipy(a,b):
#     mulitplicaton=a*b
#     return mulitplicaton
# multiplicaton_result=multiply(6,3)

# choice=int(input('enter 1 of addition, 2 for multiplcation and 3 for exit'))
# if choice==1:
#     print('the result of addition is ',addition_result)
# elif choice==2:
#     print('the result of multiplication is ',multiplicaton_result)
# elif choice==3:


# class Person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def greet(self):
#         return f'Hello, may name is (self.name) and I am (self.age) years old.'

# #creatubg instance (objects) of the person class  
# person1=Person('Alice',30)
# person2=Person('Bob',25)

# #accessing instance variable and calling methods
# print(person1.name)  #output Alice
# print(person2.name)  #output 25

# message=person1.greet()
# print(message)    #output: Hello, my name is Alsice and I am 30 years old.

# creating same without constructor
# class Person:

#     def greet(self,name,age):
#         return f'Hello, may name is {name} and I am {age} years old.'

# #creatubg instance (objects) of the person class  
# person1=Person()
# person2=Person()

# value1=person1.greet('ram',28)
# value2=person2.greet('shyam',25)
# print(value1)
# print(value2)

# class rect:

#     def area(self,length,width):
#         return length*width
# class sq(rect):

#     def sq_area(self,length):
#         value=super().area(length,length)
#         return value
# box=sq()
# final_result=box.sq_area(5)
# print(final_result)


# import matplotlib.pyplot as plt
# x=[1,2,3,4,5]
# y=[2,3,5,7,11]
# x1=[6,7,8,9,10]
# y1=[2,3,5,7,11]

# plt.plot(x,y,marker='p',linestyle='--',color='b',label='Prime Numbers')
# plt.plot(x1,y1,marker='o',linestyle='-',color='r',label='Numbers')
# plt.xlabel('X Axis')
# plt.ylabel('Y Axis')
# plt.title('Prime Numbers Plot')
# plt.legend()
# plt.show()
########################################################################
# try:
#     x=int(input('enter the number first'))
#     y=int(input('enter the number second'))
#     result=x/y
#     print('result',result)

# except ZeroDivisionError as e:
#     print(e)
#     print('you have enter the zero value for number second')
#     x=int(input('enter the number first'))
#     y=int(input('enter the number second'))
#     result=x/y
#     print('result',result)

# except ValueError as e:
#     print(e)
#     print('you have enter the character error instead of number')
#     x=int(input('enter the number first'))
#     y=int(input('enter the number second'))
#     result=x/y
#     print('result',result)

################################################################################
# try:
#     x=int(input('enter the number first'))
#     y=int(input('enter the number second'))
#     result=x/y
#     print('result',result)

# except Exception as e:
#     print(e)
#     print('you have enter the zero value for number second')
#     x=int(input('enter the number first'))
#     y=int(input('enter the number second'))
#     result=x/y
#     print('result',result)

####################################################################################
# try:
#     x=int(input('enter the age'))
#     if x>100:
#         raise Exception('Sorry , no numbers above 100')
#     elif x==0:
#         raise Exception('Sorry, age is zero')
#     print(f'my age is '(x))

# except Exception as e:
#     print(e) 
#     x=int(input('re enter the age'))    
#     print(f'my age is '(x))    

###################################################################################
# class negative_error(Exception):
#     def __init__(self, message):
#         super().__init__(message)
# class zero_error(Exception):
#     def __init__(self, message):
#         super().__init__(message)

# x=int(input('enter the age'))
# try:
#     if x<0:
#         raise negative_error('sorry, no numbers below zero')
#     elif x==0:
#         raise zero_error('sorry, age is zero')
# except negative_error as e:
#     print(e)
#     print('you have enter the negative number')
#     x=int(input('re enter the age'))
# except zero_error as e:
#     print(e)
#     print('please enter the age based on month')
#     x=int(input('enter the age based on month'))

#########################################################################
# import traceback
# def divide():
#     print('hello before try except')
#     try:
#         x=int(input('enter the number for x'))
#         y=int(input('enter the number for y'))
#         result=x/y
#         print('result ',result)

#     except Exception as e:
#         traceback.print_exc()
#         print(f'handle all exception {e}')
# divide()  

###############################file handling###########################
#open file
# file=open('temp.txt','r')
# #read file
# content=file.read()
# print(content)
# file.close() #best practice

# file=open('temp.txt',r)
# content=file.readline()
# print(content)
# file.close()

# file=open('temp2.txt','a')
# content=file.write('\n hello, my name is kshitiz')
# print(content)
# file.close()

#note: file need to close to open in next mode

#types of opening file
#type1 need to close with f.close(). also note \ need to change to /
# f=open('C:/Users/ASUS/Pictures/Screenshots/demofile.txt','r')
# value=f.read()
# print(value)
# f.close
# #if again need to open in another mode, example write mode
# f=open('C:/Users/ASUS/Pictures/Screenshots/demofile.txt','w')

#type2 file close automatically
# with open('C:/Users/ASUS/Pictures/Screenshots/demofile.txt','r') as f:#file is opened
#     value=f.read() #file is read
#     print(value)

#     print(type(value)) #it comes in string because 

# with open('C:/Users/ASUS/Pictures/Screenshots/demofile.txt','w') as f:
#     value=f.write()
#     print(value)    

# with open('C:/Users/ASUS/Pictures/Screenshots/demofile.txt','r') as f:#file is opened
#     value=f.read() #file is read
#     value='Hi'+value[4:]
#     print(value)  

# approach 1 of read
# with open('C:/Users/ASUS/Pictures/Screenshots/demofile.txt','r') as f:#file is opened
#     value=f.read() #file is read
#     print(value)

# approach 2 of read
# with open('C:/Users/ASUS/Pictures/Screenshots/demofile.txt','r') as f:#file is opened
#     value=f.readline() #file will read first line only
#     print(value)
#     line2=f.readline()
#     print(line2)
#     line3=f.readline()
#     print(line3)

#replace Hello with hi and good luck with bad luck

# with open('E:/demofile.txt','r') as f:
#     content=f.read()
#     content='Hi'+content[5:68]+'Bad Luck!'
#     print(content)


# approach 3 of read
# with open('C:/Users/ASUS/Pictures/Screenshots/demofile.txt','r') as f:#file is opened
#     for row in f:
#         print(row)

# approach 4 of read
# with open('C:/Users/ASUS/Pictures/Screenshots/demofile.txt','r') as f:#file is opened
#     value=f.readlines()
#     print(value)

# approach 4 of read
# with open('C:/Users/ASUS/Pictures/Screenshots/demofile.txt','r') as f:#file is opened
#     value=f.readlines()
#     print(value)
#     value = [value.strip() for value in f.readlines()]
#     output=[data.strip('\n') for data in value]#changing \n
#     print(output)

#approach of write
# with open('C:/Users/ASUS/Pictures/Screenshots/demofile.txt','w') as f:#file is opened
#     value=f.write('Hello!')
#     value=f.write('\n World')

# import csv

# with open('data123.csv','r') as file:
#     csv_reader=csv.reader(file)
#     print(csv_reader)#it will give object
#     header=next(csv_reader) #to skip header
#     for row in csv_reader:
#         print(row)
#         print(type(row))

#print only ram ktm,shyam lalitpur hari bhaktapur
# import csv

# with open('data123.csv','r') as file:
#     csv_reader=csv.reader(file)
#     print(csv_reader)#it will give object
#     header=next(csv_reader) #to skip header
#     for row in csv_reader:
#         print(row[0:3:2])
        

#example to write in csv
# import csv
# data=[
# ['Alice', 30,'London'],
# ['Bob',25,'Paris'],
# ['Charlie',35,'Berlin']

# ]

# with open('newdata123.csv','w',newline='') as file:
#     csv_writer=csv.writer(file)
#     csv_writer.writerow(['Name','Age','City']) #as header
#     for row in data:
#         csv_writer.writerow(row)

#example to write in csv, asking with user
# import csv


# with open('newdata123.csv','a',newline='') as file:
#     csv_writer=csv.writer(file)

#     data.append(City)
#     data.append(science)
#     data.append(english)
#     data.append(math)
#     csv_writer.writerow(data)



#example to write in csv, using dictionary
# import csv


# with open('newdata123.csv','r',newline='') as file:
#     data=csv.DictReader(file)
#     for row in data:
#         print(row)

#example to write in csv
# import csv
# data=[
# ['Name':'Alice', 'Age':30,'City':'London'],
# ['Name':'Bob','Age':25,'City':'Paris'],
# ['Name':'Charlie','Age':35,'City':'Berlin']

# ]
#writing data to csv using DictWriter
# file_path=dictfile.csv 
# fieldnames=['Name','Age','City']

# with open(file_path,mode='w',newline='') as file:
#     writer=csv.DictWriter(file,fieldnames=fieldnames)
#     writer.writeheader() #write header row
#     for row in data:
#         writer.writerow(row)

# import pandas as pd
# df=pd.read_csv('data.csv')
# df.fillna(130,inplace=True)
# print(df)

# df.fillna({'Calories':130},inplace=True)
# print(df)

# df=pd.read_csv('data.csv',parse_dates=['Date'])
# print(type(df.Date[1]))

# print(df.duplicated())
# df.drop_duplicates(inplace = True)
# print(df)

#lambda function

# square=lambda x:x**2
# print(square(5))

# square=lambda a,b:a+b
# print(square(5))

# numbers=[1,2,3,4,5]
# squared=list(map(lambda x:x**2,numbers))
# print(squared)
#squared will be [1,4,9,16,25]

# alternate method
# numbers=[1,2,3,4,5]
# new_list=[]
# for x in numbers:
#     new_list.append(x**2)

# alternate method using function
# def sq(x):
#     return x**2
# new_numbers=list(map(sq,numbers))

#filter
# numbers=[1,2,3,4,5,6,7,8,9,10]
# even_numbers=list(filter(lambda x:x%2==0,numbers))
# print(even_numbers)

# alternate method using function
# list=[1,2,3,4,5,6,7,8,9,10]
# def even(list):
#     for i in list:
#         if i%2==0:
#             return i
#         i+=1

# print(even(list))

#Example 1: summing up a list of numbers
# from functools import reduce
# numbers=[1,2,3,4,5]
# sum=reduce(lambda x,y:x+y,numbers)
# print(sum) #output: 15 (which is 1+2+3+4+5)

# #Example 2: Finding the maximum numbers in list
# numbers=[3,8,1,6,2]
# max_num=reduce(lambda x,y: x if x>y else y,numbers)
# print(max_num)

# # Example 3: Concatenating strings in a list
# words = ["Hello", " ", "World", "!"]
# sentence = reduce(lambda x, y: x + y, words)
# print(sentence)  # Output: "Hello World!"

# # Example 4: Using an initializer
# numbers = [1, 2, 3, 4, 5]
# product = reduce(lambda x, y: x * y, numbers, 1)
# print(product)  # Output: 120 (which is 1 * 1 * 2 * 3 * 4 * 5)

# import os

# current_dir=os.getcwd() #get current working directory
# files=os.listdir(current_dir) #list files in a directory

# import random
# random_number=random.randint(1,10)  #generate a random interger between 1 and 10

# #shuffle list
# my_list=[1,2,3,4,5]
# random.shuffle(my_list)
# print(my_list)

# import random

# # Generating random numbers
# print("Random float:", random.random())
# print("Random integer between 1 and 10:", random.randint(1, 10))
# print("Random choice from a list:", random.choice(['apple', 'banana', 'cherry']))

# # Shuffling a list
# my_list = [1, 2, 3, 4, 5]
# random.shuffle(my_list)
# print("Shuffled list:", my_list)

# # Selecting a sample from a population
# population = range(1, 11)
# sample = random.sample(population, 5)
# print("Random sample from population:", sample)

# import math

# # Trigonometric functions
# print("sin(pi/2):", math.sin(math.pi / 2))
# print("cos(pi/2):", math.cos(math.pi / 2))
# print("tan(pi/4):", math.tan(math.pi / 4))

# # Exponential and logarithmic functions
# print("exp(1):", math.exp(1))
# print("log(e):", math.log(math.e))
# print("log10(10):", math.log10(10))

# # Power and root functions
# print("2^3:", math.pow(2, 3))
# print("sqrt(25):", math.sqrt(25))

# type 1   
# import mymodule

# mymodule.greeting('ram')

#type2
# import mymodule as m
# m.greeting('ram')

#type 3
# from mymodule import greeting,sum
# greeting('ram')
# sum(1,2)

#alternate method of type 3
# from mymodule import greeting as g,sum as s
# g('ram')
# s(1,2)

# import mymodule


#Decorator

#with out parameter function and without parameter decorator
# def decorator1(fun): #fun=say_hello
#     def wrapper():
#         print('something before function runs')
#         fun()
#         print('something after the function runs')
#     return wrapper

# @decorator1
# def say_hello():
#     print('hello')
# say_hello()

#with parameter function and without parameter decorator
# def decorator1(fun): #fun=say_hello
#     def wrapper(*args,**kwargs):
#         print('something before function runs')
#         fun(*args,**kwargs)
#         print('something after the function runs')
#     return wrapper

# @decorator1
# def say_hello(x,y):
#     print('hello',x,y)
# say_hello('abc','der')

#with parameter functionand with parameter in decorator
# def greaterdecorator(value):
#     def decorator1(fun): #fun=say_hello
#         def wrapper(*args,**kwargs):
#             print('my name is: ',value)
#             print('something before function runs')
#             fun(*args,**kwargs)
#             print('something after the function runs')
#         return wrapper
#     return decorator1

# @greaterdecorator('ram')
# def say_hello(x,y):
#     print('hello',x,y)
# say_hello('abc','der')


# import time
# def execution_time(func):#func=example_function

#     def wrapper(*args,**kwargs):
#         start_time=time.time()
#         result=func(*args,**kwargs)
#         end_time=time.time()
#         print(f'execution time of {end_time - start_time:.4f} seconds')
#         return result
#     return wrapper

# #example usage
# @execution_time
# def example_function(n):
#     total=0
#     for i in range(n):
#         total+=i
#     return total
# value=example_function(1000000)

import sqlite3
#connect to a database (creates a ne w one if it doesn't exist)
conn=sqlite3.connect('mydatabase.db')

#Define table structure
cursor=conn.cursor()

# cursor.execute('''
#                CREATE TABLE IF NOT EXISTS users(
#                id INTEGER PRIMARY KEY,
#                username TEST NOT NULL,
#                age INTEGER,
#                email TEXT UNIQUE
               
#                )
#                ''')
              
               



# #Insert a single record
# cursor.execute("INSERT INTO users (username,age,email) VALUES ('Alice',30,'alice@example.com')")
# #Commit the transaction
# conn.commit()

# #insert multiple record
# users=[
#     ('Bob',25,'bob@example.com'),
#     ('Charlie',35,'charlie@example.com')
# ]
# cursor.executemany('INSERT INTO users (username,age,email) VALUES (?,?,?)',users)

# #Commit the transaction
# conn.commit()

# Retrive all records
# to read no need commit, need feth instead
# cursor.execute('SELECT * FROM USERS')
# rows=cursor.fetchall()
# # print(rows) #gives list of tuple
# for row in rows:
#     print(row)

#Retrive record with a condition (WHERE Clause)
# cursor.execute('SELECT* FROM users WHERE age>30')
# filtered_rows=cursor.fetchall()
# for row in filtered_rows:
#     print(row)

# #update records
# cursor.execute("UPDATE users SET AGE=31 WHERE username='Alice'")
# conn.commit()

#Delete records
cursor.execute("DEKETE FROM users WHERE username='Bob")
conn.commit











   













    
    


        
  





    








  



   
    









    











      
      