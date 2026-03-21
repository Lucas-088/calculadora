print("===============================================")
print('Olá, Seja bem vindo!')
print("===============================================")
print('Calculadora feita para fins Educativos.')
print("===============================================")
print("USE APENAS NÚMEROS!!!")
print("===============================================")

n1=int(input ("digite um número :"))
n2=int(input ("digite outro número :"))
s=input ("selecione a forma da equaçao : + - * / ")

if s== '+':
 print(n1+n2)

elif s== '-':
 print(n1-n2)
 

elif s== '*':
 print (n1 * n2)

elif s== "/":
     if n2== 0:
       print('Não é possível dividir por zero')
     else:
        print (n1/n2)