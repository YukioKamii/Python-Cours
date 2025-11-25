# 1 ------------------------------------------------------------------------->

#deja fait


# <------------------------------------------------------------------------- 2

# num1 = input("entrez un nombre: ")
# num2 = input("entrez un deuxieme nombre: ")
# num3 = input("entrez un troisieme nombre: ")

# def find_maximum(n1, n2, n3):
#     maximum = max(int(n1), int(n2), int(n3))
#     print(f"Le nombre maximum est : {maximum}")

# find_maximum(num1, num2, num3)

# 3 ------------------------------------------------------------------------->

# number = int(input("entrez un nombre: "))

# def additional_sequence(n):
#     total = 0
#     for i in range(1, n + 1):
#         total += i
#     print(f"La somme des nombres de 1 à {n} est : {total}")

# additional_sequence(number)

#  <------------------------------------------------------------------ EXO 4

#Écrire un programme qui demande deux entiers a et b, puis affiche le quotient et le reste de la division euclidienne de a par b.

# a = int(input("Entrez le premier entier (a) : "))
# b = int(input("Entrez le deuxième entier (b) : "))

# def division_euclidienne(a, b):
#     quotient = a // b
#     reste = a % b
#     print(f"Le quotient de la division euclidienne de {a} par {b} est : {quotient}")
#     print(f"Le reste de la division euclidienne de {a} par {b} est : {reste}")

# division_euclidienne(a, b)


#   EXO 5   ------------------------------------------------------------------>

# number = int(input("Entrez un nombre entier : "))
# def is_perfect_square(n):
#     if n < 0:
#         print(f"{n} n'est pas un carré parfait.")
#         return
#     root = int(n**0.5)
#     if root * root == n:
#         print(f"{n} est un carré parfait.")
#     else:
#         print(f"{n} n'est pas un carré parfait.")

# is_perfect_square(number)


#   <------------------------------------------------------------------ EXO 6


# n = int(input("Entrez un nombre entier : "))
# def find_divisors(num):
#     divisors = []
#     for i in range(1, num + 1):
#         if num % i == 0:
#             divisors.append(i)
#     print(f"Les diviseurs de {num} sont : {divisors}")

# find_divisors(n)


#   EXO 7   ------------------------------------------------------------------>

# text = input("Entrez un texte : ")
# def count_vowels_recursive(s):
#     vowels = "aeiouAEIOU"
#     if not s:
#         return 0
#     else:
#         return (1 if s[0] in vowels else 0) + count_vowels_recursive(s[1:])


# print(f"Le nombre de voyelles dans le texte est : {count_vowels_recursive(text)}")

#   <------------------------------------------------------------------ EXO 8

#Écrire un programme qui génère la suite de Fibonacci jusqu'à un nombre n donné par l'utilisateur avec une fonction récursive.

n = int(input("Entrez un nombre entier : "))
def fibonacci_recursive(limit, a=0, b=1):
    if a > limit:
        return
    print(a, end=' ')
    fibonacci_recursive(limit, b, a + b)

fibonacci_recursive(n)