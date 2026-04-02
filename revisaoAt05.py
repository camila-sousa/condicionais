a = float(input("digite um numero :"))
b = float(input ( " digitr outo numero:"))
op =input("digite a operação desejada +,-,*,/ :")
if op == "+":
    print ( "a soma de ",a, "e",b, "é", a+b)
elif op=="-":
    print ("a subtração de " ,a, "e",b , "é", a-b)
elif op=="*":
    print ("a multiplicação de ",a, "e",b, "é", a*b)
elif op=="/":
    if b!=0:
        print ("a divisão de ",a, "e",b, "é", a/b)
    else:
        print ("não é possivel dividir por zero")
else:
    print("operação invalida")