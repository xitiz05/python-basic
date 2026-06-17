# weather={
# 'days':['sunday','monday','tuesday','wednesday','thursday'],
# 'temperature':[32,31,30,29,28],
# 'windspeed':[10,11,14,16,20],
# 'climate':['sunny','sunny','cloudy','windy','rainy']

# }
# import pandas as pd
# df=pd.DataFrame(weather)

# df=pd.read_csv('excel practice.csv',skiprows=10)
# print(df)
# df1=pd.read_csv('excel practice.csv',nrows=3)
# print(df1)
# df3=pd.read_csv('excel practice.csv',header=None)
# print(df3)  
# df3.columns=[0,1,2]
# print(df3)
# df4=df3.to_csv('test1.csv',index=False)
# df=pd.read_csv('excel practice.csv',na_values={'Date1':['na','n/a','NA','N/A'],'ITEMS1':['NA','N/A','na','n/a']})
# print(df)
# df.to_csv('test3.csv',index=False)
# df=pd.read_excel('stock_data.xlsx','Sheet1')
# df2=df.to_excel('another.xlsx',sheet_name='stocks',index=False)
# df=pd.read_csv("weather_data.csv",parse_dates=['day'])
# print(df)
# print(type(df.day[1]))
# df.set_index('day', inplace=True)
# df.to_excel('test5.xlsx')
# new_df=df.fillna(0)
# print(new_df)
# next_df=df.fillna({
#     'temperature':0,
#     'windspeed':0,
#     'event':'no event'
#     })
# print(next_df)
# print(df)
# new_df=df.bfill()
# print(new_df)

# new_df=df.interpolate()

# dt=pd.date_range('01-01-2017' , '01-11-2017')
# idx=pd.DatetimeIndex(dt)
# df=df.reindex(idx)
# print(df)
# import pandas as pd
# df=pd.read_csv('weather_by_cities.csv')

# g=df.groupby('city')
# for city, city_df in g:
#     print(city)
#     print(city_df)
# print(g.get_group('new york'))

# print(g.max())

# print(g.mean())

# print(g.describe())

# %matplotlib inline

# g.mean().plot()

# text = "kathmandu" , use for loop to count a e i o u

# give number of vowel in text=['kathmandu']
# count=0
# text='kathmandu'
# for i in text:
#     if i in 'aeiou':
#         print(i)
#         count+=1
        
# print(count)

# print kshitiz engineer engineer engineer 5 times using while loop

# for i in range(5):
#     print('kshitiz ',end='')

#     for j in range(5):
#         print('engineer ',end='')
#     print()
# i=0
# while i<5:
#     print('kshitiz ',end='')
#     i+=1
#     j=0
#     while j<5:
#         print('engineer ',end='')
#         j+=1
#     print()
    

# i=0
# while i<5:
#     print("Kshitiz ",end="")
#     j=0
#     while j<5:
#         print("Engineer ",end="")
#         j+=1
#     print()
#     i+=1

#ask number of candies and print out of stock if it is greater than 8
# count=int(input('how many candies '))
# i=0
# while i<=count:
#         i+=1
#         print('candy')
        
#         if i==8:
#             print('out of stock')
#             break
# while True:
#     n1=int(input('enter first number '))
#     n2=int(input('enter second number '))

#     choice=int(input('''enter your choice: 
#                 1. addition, 
#                 2.subtraction, 
#                 3.division, 
#                 4.mulitplication 
#                 5.exit
#     ''')) 
#     if choice==1:
#         print('addition is ',n1+n2)
#     elif choice==2:
#         print('subtracton is ',n1-n2)
#     elif choice==3:
#         print('division is ',n1/n2)
#     elif choice==4:
#         print('multiplication is ',n1*n2)
#     elif choice==5:
#         print('exiting')
#         break

# take user input sum all user input,  if 0 eneterd by user then exit and display sum, skip 50 in sum
# sum=0
# while True:
#     n1=int(input('enter a number to calculate sum '))
#     if n1==50:
#         print('ignore number 50')
#         continue
#     elif n1==0:
#         print('exiting ')
#         break
#     sum=sum+n1
#     print('sum of number is ',sum)
# x=0
# while x<=10:
#     if x%2==0:
#         print(x)
   
#     x+=1
# while True:

#     age = input("Enter age: ")

#     if age.isdigit():
#         break

#     print("Invalid input") 
    
# Find sum of numbers from 1 to n
# sum=0
# i=1
# n=int(input('enter a number'))
# while i<=n:
#     sum=sum+i
#     i+=1
# print('sum is ',sum)
#reverse countdown from 10 to 1
# for i in range (10,0,-1):
#     print(i)
# i=10
# while i>=1:
#     print(i)
#     i=i-1
# ask password until correct password admin123 is entered
# while True:
#     p=str(input('enter a password'))
#     if p=='admin123':
#         print('correct password')
#         break
#     else:
#         print('invalid password')
    
# Count digits in a number example input: 123 count 4
# digit=int(input('enter a digit'))
# x=0
# while x>=digit:
#     for i in digit:
#         i+=1





# for i in range(5):
# for m in range(7):
#     for j in range(m):
#         print(j,end='')
#     print()

# for i in range(6):
#     for j in range(i+1):
#         print(j,end='')
#     print()

# x=int(input('how many candies? '))
# i=1
# while i<=x:
#     print('candy')
#     i+=1

#     if i>8:
#         print('out of stock')
#         break

# 1
# 12
# 123
# 1234
# 12345
# 1234
# 123
# 12
# 1
# 
# for r in range(6): 
#     for c in range(r): 
#         print(c,end='')
#     print()       

# r=0
# c=0
# # while r<6:
#     while c<6:
#         print(c,end='')
#         c+=1
#     # r+=1
#     # print()
# index=0
# s='Hello, World'
# for i in s:
#     print(i,':',index)
#     index+=1
# s='Hello, World'
# for i in range(len(s)):
#     print(s[i],':',i)


# s='Hello, World'
# i=0
# while i<len(s):
#     print(s[i],':',i)
#     i+=1

'''question1:if palindrom print yes string is palindrome
if not palindrom print no string is not palindrom'''
''' question2:check prime number or not'''

# s=str(input('enter a word '))
# print(len(s))
# i=0
# j=len(s)-1
# print(s[i])
# print(s[j])
# palindrome=False
# while i<=j:
#     if s[i]==s[j]:
#         palindrome=True
#         i+=1
#         j-=1
#     break
    
# if palindrome==True:
#     print('the given word is palindrome ')
# else:
#     print('the given word is not')
    
# numbers = [1, 20, 3, 49, 5]
# max=numbers[0]

# while i<len(numbers):

    
# sum=0
# for i in numbers:
#     max=max(i)
# # for i in numbers:
#     sum=sum+i
# print(sum)


# sum=0
# i=0
# while i<=len(numbers):
#     sum=sum+i
#     i+=1
# print(sum)

# 54321
# 5432
# 543
# 54
# 5
#print
# 01
# 012
# 0123
# 01234
# 012345

# for r in range(6):
#     for c in range(r):
#         print(c+1,end='')
# #     print()
# for r in range(6):
#     for c in range(6,r,-1):
#         print(c,end='')
#     print()
# s=int(input('enter a number '))
# primenumber=True
# if s==1:
#     print('it is prime number')
# elif s%2==0 or s%3==0 or s%5==0:
#     print('it is prime number')
# else:
#     print('it is not prime number')
# s='Hello'
# s='h'+s[1:]+' python'
# print(s)
# given_template='#######hello#world########'
# question='HELLO WORLD'
# value_lower=question.lower()
# value_hash=value_lower.replace(' ','#')
# print(value_hash)
# print(given_template.rstrip())

# leftcount=len(given_template.rstrip('#'))
# rightcout=len(given_template.lstrip('#'))
# finalword=(leftcount*"#")+value_hash+(rightcout*'#')
# print(finalword)

'''
question1:
fruits=['Apple','apple','banana','orange','grapes','pine']
result=['banana','orange','grapes','pine']
take user input to remove the items if duplicate is found remove both
'''
# fruits=['Apple','apple','banana','orange','grapes','pine','banana','Guava','Orange']
# for i in range (len(fruits)):
#     fruits[i]=fruits[i].lower()
# print('old fruits in lower case ',fruits)
# new_fruits=[]
# for i in fruits:
#     if i not in new_fruits:
#         new_fruits.append(i)
# print('unique fruits ',new_fruits)

'''
question2:
fruits=['apple','apple','banana','orange','grapes','pine','banana','banana']
result=['apple','banana','orange','grapes','pine']
remove only duplicate and make fruit list unique, dont use set
'''
# fruits=['apple','apple','banana','orange','grapes','pine','banana','banana']
# unique_fruits=[]
# for i in fruits:
#     # print(i)
#     if i not in unique_fruits:
#         unique_fruits.append(i)
# print('list of unique fruits are: ',unique_fruits)


# # second
# number=[1,2,3,4,5,6]
# new_list=[]
# # for num in number:
# #     if num%2==0:
# #         new_list.append('even')
# #     else:
# #         new_list.append('odd')
# new_list=['even' if num%2==0 else 'odd' for num in number]

# print(new_list)
# fruits=[]
# while True:
#     choice=int(input('''
#     choose any of option
#     1.Add
#     2.Update
#     3.Delete
#     4.view
#     5.exit    
#                      ''') )
#     if choice==5:
#         print('exiting>>>>')
#         break
#     elif choice==1:
#         value=input('enter your fruits name')
#         fruits.append(value)
#         print('added successfully....')
#     elif choice==2:
#         old_value=input('enter your value to be updated')
#         if old_value in fruits:
#             new_value=input('enter new value to be updated')
#             for i in range (len(fruits)):
#                 if fruits[i]==old_value:
#                     fruits[i]=new_value
#             print('Fruits are updated successfully')
#         else:
#             print('Fruits to be updated not found')
#     elif choice==3:
#         index=int(input('enter index position of value to be deleted'))
#         if 0<=index and index<len(fruits):
#             fruits.pop(index)
#             print('fruits is deleted successfully')
#         else:
#             print('invalid index of fruits')
#     elif choice==4:
#         print('display fruit list: ',fruits)
#     else:
#         print('invalid option is choosed')
    

# user={
#     'name':'kshitiz',
#     'age':'41',
#     'city':'kathmandu'
# }
# print(user)
# print('name' in user)
# print(user['age'])
# print(user.get('age'))
# print(user.keys())
# print(user.values())
# for i in user:
#     print(i,user[i])
# set1={1,2}
# set2={2.3,4}
# set3={5,6}
# print(set1.update(set2,set3))

# mixed_dict={
# 1:'one',
# '2':'two',
# (1,2):'tuple'

# user={
#     'name':'ram',
#     'roll':'5',
#     'city':'kathmandu'
# }
# # user['name']
# # user.get('name')
# for i in user:
#     print(i,user[i])

# student={
# 'name':'ram',
# 'address':'ktm'
# 'marks':[10.30,40,50], avoid negative marks
# 'total marks':150,
# 'contact':[9834567890,9701234567] avoide mobile number less than 10 and greater than 10

# }

# students = {}
# n=int(input('how many students you want to add: '))
# for i in range(n):
#     student = {}
#     student['name'] = input('enter student name: ')
#     student['address'] = input('enter student address: ')

#     marks = []
#     total_subject = int(input('How many Subject? '))

#     j = 0
#     total_marks = 0

#     while j < total_subject:
#         marknumber = int(input('enter number of student marks: '))

#         if marknumber < 0:
#             print('Invalid marks, please type again: ')
#             continue
#         else:
#             marks.append(marknumber)
#             total_marks += marknumber
#             print('marks updated')
#             j += 1   # increment only on valid input

#     student['marks'] = marks
#     student['total_marks'] = total_marks


#     contact = []
#     count = int(input('how many mobile number: '))

#     k = 0
#     while k < count:
#         contact_number = input('Enter contact number: ')

#         if len(contact_number) != 10 or not contact_number.isdigit():
#             print('Invalid Contact Number, please type again: ')
#             continue
#         else:
#             contact.append(contact_number)
#             k += 1   # increment only on valid input

#     student['contact'] = contact
#     students[i]=student
# print(students)





    















   



      
 
            
      
   
    
    
    


    




    
    








