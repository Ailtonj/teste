
while True:
    num1 = float(input("Informe o primeiro numero: "))
    num2 = float(input("Informe o segundo  numero: "))
    op = input("Informe a Operação: \n1 - soma\n2 - subtracao\n3 - multiplicacao\n op: ")
    if op == '1':
        print(num1 + num2)
        break
    elif op == '2':
        print(num1 - num2)
        continue
    elif op == '3':
        print(num1* num2)
        break
    else: 
        print("opção invalida")
print("Programa encerrado")