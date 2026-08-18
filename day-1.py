# first_name = "Shidhin"
# last_name = "Das"
# age = 30
# experience = 5.5
# value = None
# is_developer = True

#1. print method [print()]

# print("Hello, Gen AI!!!!!!!!!!!");
# print(name);
# print(age);
# print(experience);
# print(value)

#2. type method [type()]

# print(type(name))
# print(type(age))
# print(type(experience))
# print(type(value))
# print(type(is_developer))

#3. String concatination

# print(first_name + " " + last_name)

#4. fstring : f teel spython to evalute the experssion inside the curlybarces {}

# print(f" My name is {first_name} {last_name} and my age is {age} i have total {experience} experience ");

#5. Numbers and Operators

# a = 10
# b = 5
# c = 3

# print(a + b);
# print(a-b)
# print(a*b)
# print(a/c)
# print(a//c) # floor divison
# print(a%c) #modulous
# print(b ** c)

# 6. Comparison Operator

# age = 18

# print(age > 30)
# print(age < 30)
# print(age >= 30)
# print(age <= 30)
# print(age != 30)
# print(age == 30)


# 7. Logical Operator

# age = 14
# has_Experienced = True

# print(age > 18 and has_Experienced)

# is_Student = False
# print(not is_Student)


# 8. Input Method

# name = input("Enter your Name")
# print(f"Hello {name}")
# print(type(name)) # input always return string

# age = int(input("Enter your age "))
# print(f"Your age is {age}");
# print(type(age))

#9. Small Example

# name= "Shidhin"
# role = "AI Developer"
# experienced = 5.5
# learing_ai = True

# print(f"""
# name: {name}
# role: {role}
# experienced : {experienced}
# learing_ai : {learing_ai}
# """)

#10. Another Example

# name = input("Enter your name")
# age = int(input("Enter your age"))

# print(f"Your name is {name}")
# if age > 18:
#     print("You are adult")
# else:
#     print("You are Minor")

# 11.Exercise 1

# name = "Shihdin"
# age = 30
# height = "174cm"
# is_learning_AI = True

# print(f"""
# name = {name}
# age = {age}
# height = {height}
# is_learning_AI = {is_learning_AI}
# """)

#12. Exercise 2

# first_name = "Shidhin"
# last_name = "Das"

# print(f"{first_name} {last_name}")

#13. Exercise 3

# name = input("Enter your name")
# age = int(input("Enter your age"))
# experience = float(input("Enter your experience"))

# print(f"Hello {name}, you are {age} year old and have {experience} year of experience")

#14. Exercise 4

name = input("Enter your name")
age = int(input("Enter your age"))
experience = float(input("Enter your experience"))
knows_Python = input("Do you know python(Yes/No)").lower()

print(f"Your name is {name} and age {age} with {experience} year of experience")

if knows_Python == "yes":
    print("As you know python then you can learn AI")
else:
    print("Start with python fudamentals")