print("===============================================")
print('Olá, Seja bem vindo!')
print("===============================================")
print('Calculadora feita para fins Educativos.')
print("===============================================")
print("USE APENAS NÚMEROS!!!")
print("===============================================")
historico=[]

while True:
  n1=int(input ("digite um número :"))
  n2=int(input ("digite outro número :"))
  s=input ("selecione a forma da equaçao : ( + - * / ):")
  resultado = None
  conta = None

  if s== '+':
   resultado = n1+n2
 
  elif s== '-':
   resultado = n1-n2
  
  elif s== '*':
   resultado = n1 * n2
  
  elif s== "/":
      if n2 == 0:
        print('Não é possível dividir por zero')
      else:
          resultado = n1/n2
         
        
  conta = f"{n1} {s} {n2} = {resultado}"
  historico.append(conta)

 
  print("======CALCULADORA======")        
  print("Resultado:", resultado)
  if resultado % 2 == 0:
   print("O resultado é par!")
  else :
    print("O resultado é inpar!") 
  print("=======================")
  
 
  continuar=input("Deseja continuar? (S/N) :")
  if continuar == "N":
    print("======Historico======")
    for item in historico:
      print(item)
    print("=====================")  
    break
    



