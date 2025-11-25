
#   EXO 4   ------------------------------------------------------------------>

# num1 = input("Please enter a number: ")
# num2 = input("Please enter another number: ")

# def is_pair(num1, num2):
#         number1 = float(num1)
#         number2 = float(num2)
#         if number1 % 2 == 0 and number2 % 2 == 0:
#             print("Both numbers are even.")
#         elif number1 % 2 != 0 and number2 % 2 != 0:
#             print("Both numbers are odd.")
#         else:
#             print("One number is even and the other is odd.")

# is_pair(num1, num2)
     

#   <------------------------------------------------------------------ EXO 5


# user_age = input("Please enter your age: ")

# def check_age(age):
#     age_num = int(age)
#     if age_num <= 5:
#         print("Bebe")
#     elif age_num >= 6 and age_num <= 7:
#         print("Gamin")
#     elif age_num >= 8 and age_num <= 9:
#         print("Pupille")
#     elif age_num >= 10 and age_num <= 12:
#         print("Jeune")
#     else:
#         print("Ado ou plus")

# check_age(user_age)


#   EXO 6   ------------------------------------------------------------------>

# my_list = [1, 2, 3, 4, 5]
# def reverse_list(input_list):
#     reversed_list = input_list[::-1]
#     print(reversed_list)

# reverse_list(my_list)


#   <------------------------------------------------------------------ EXO 7


# user_string = input("Écrivez une phrase: ")
# def count_vowels(input_string):
#     vowels = "aeiouAEIOU"
#     count = 0
#     for char in input_string:
#         if char in vowels:
#             count += 1
#     print(f"Le nombre de voyelles dans la chaîne est : {count}")

# count_vowels(user_string)


#   EXO 8   ------------------------------------------------------------------>


# number = int(input("Please enter a number: "))

# def fibonacci_until(n):
#     a, b = 0, 1
#     while a <= n:
#         print(a, end=' ')
#         a, b = b, a + b
#     print()  # For a new line after the sequence

# fibonacci_until(number)

#   <------------------------------------------------------------------ EXO 9


# my_dict = {'a': 1, 'b': 2, 'c': 3}
# for key, value in my_dict.items():
#     print(f"Clé: {key}, Valeur: {value}")


#   EXO 10   ------------------------------------------------------------------>

# string_list = ["souris", "timothé", "mabite", "sashnekzer", "chaton"]
# def longest_string(strings):
#     longest = ""
#     for string in strings:
#         if len(string) > len(longest):
#             longest = string
#     print(f"La plus longue chaîne est : {longest}")

# longest_string(string_list)