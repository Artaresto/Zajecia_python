#kalkulator
# a = float(input("Podaj pierwszą liczbę: "))
# b = float(input("podaj drugą liczbę"))
# dzialanie = input("Podaj dzialanie: (*, /, -,  +)")
#
# if dzialanie == "+":
#     wynik = a + b
# elif dzialanie == "-":
#     wynik = a - b
# elif dzialanie == "*":
#     wynik = a * b
# elif dzialanie == "/":
#     if b == 0:
#         print("Nie można dzielić przez 0")
#     else:
#         wynik = a / b
# else:
#     print("Nieznane działanie")
# print(f"{wynik}")

#pętle
# for i in range(5):
#     print(i)

# for i in range(11,6,-1):
#     print(i)
# n = int(input("liczba"))
# for i in range(1,11):
#     print(f"{n}x{i}={n*i}")

#tabliczka mnożenia do 10 pętle for
# for n in range(1,11):
#     for i in range(1,11):
#         print(f"{n}x{i}={n*i}")
#     print("-----")

#pętle while
# licznik = 0
# while licznik < 5:
#     print(licznik)
#     licznik = licznik + 1

# haslo = ""
# while haslo != "Adam":
#     haslo = input("Podaj Haslo")
# print("Brawo")

#prosty program z while
liczba = int(input("Podaj liczbe"))
suma = 0
if liczba < 0:
    liczba = liczba * -1

while liczba > 0:
    suma = suma + liczba
    liczba = liczba - 1
    print(suma)
print(f"wynik całkowity wynosi {suma}")