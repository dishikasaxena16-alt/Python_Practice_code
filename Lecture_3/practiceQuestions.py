#1. program to ask the user to enter the names of 3 favourite movies and print them in a list
# movie1 = input("enter name of 1st favourite movie")
# movie2 = input("enter the name of 2nd favourite movie")
# movie3 = input("enter the name 3rd favourite movie")
# movies = [movie1, movie2, movie3]
# print(movies)

#another method
# movies = []
# movies.append(input("enter 1st movie"))
# movies.append(input("enter 2nd movie"))
# movies.append(input("enter 3rd movie"))
# print(movies)

#2. program to check whether a list is a palindome or not
# list = [1, 2, 3, 2, 1]
# copy = list.copy()
# copy.reverse()
# if (list == copy):
#     print("list is a palindrome")
# else:
#     print("list isn't a palindrome")

#3. program to count number of students with "A" grade in the following tuple then convert into list and sort from "A" to "D"
# grades = ("D", "C", "A", "A", "B", "B", "A")
# print("the no. of students with grade 'A' are", grades.count("A"))
# list = list(grades)
# list.sort()
# print(list)



# n = int(input() . strip())
# if n%2!=0 :
#     print("Wierd")
# elif 2<=n<=5 :
#     print("Not Wierd")
# elif 6<=n<=20 :
#     print("Wierd")
# else :
#     print("Not Wierd")

#dictionary in python
info = {
    "name" : "DishikaSaxena",
    "CGPA" : "9.9",
    "marks" : [98, 97, 99],
    "Subjects" : ["python", "c", "java"],
    }
print(info)
print(type(info))