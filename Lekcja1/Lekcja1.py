Imie = "Adam" #string
wiek = 17 #int
srednia = 5.2 #float
pelnoletnosc = False #bool

print(f"Moje imie to {Imie} mam {wiek} lat")

Sprawdzenie_imienia = input("Sprawdzenie imienia: ")
wiek_tekst = input("ile masz lat?")
wiek_int = int(wiek_tekst)

print(f"Hej, mam na imie {Sprawdzenie_imienia}, mam {wiek_int} lat. ")
print(f"Za rok będę miał {wiek_int+1} lat.")

a = 17
b = 5
c = a + b
print(c)

print(a/b) #dzielenie
print(a//b) #dzielenie calkowite
print(a%b) # reszta z dzielenia
print(b**2) #potegi


waga = float(input("Jaką masz wagę"))
wzrost = float(input("Jaki masz wzrost w metrach"))
bmi = waga / (wzrost ** 2)
print(f"{bmi:.1f}")


liczba = int(input("liczba: "))
if liczba % 2 == 0:
    print("Liczba jest parzysta")
elif liczba % 2 == 1:
    print("Liczba jest nieparzysta")
else:
    print("jest to zero")

