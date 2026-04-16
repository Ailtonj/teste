a = int(input("digite uma idade"))
b = int(input("digite outra idade"))
c = int(input(""))

if a > b and a < c:
    print(a)
elif a < b and a > c:
    print(a)
elif b > a and b < c:
    print(b)
elif b < a and b > c:
    print(b)
else:
    print(c)
