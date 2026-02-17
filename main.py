# Dois valores de entrada: numero A, numero B
# Operações basicas = soma, subtração, multiplicação, divisão

continuar = True

while continuar:
    numero_a = int(input("Digite o numero A: "))
    numero_b = int(input("Digite o numero b: "))
    operacao = input("Digite a operacao (+, -, *, /): ")

    if operacao == "+":
        soma = numero_a + numero_b
        print(f"A soma é: {soma}")
    
    elif operacao == "-":
        subtracao = numero_a - numero_b
        print(f"A subtracao é: {subtracao}")
    
    elif operacao == "*":
        multiplicacao = numero_a * numero_b
        print(f"A multiplicacao é: {multiplicacao}")
    
    elif operacao == "/":
        divisao = numero_a / numero_b
        print(f"A divisao é: {divisao}")
    
    elif operacao == "x":
        continuar = False
        print("Encerrando o programa...")
        break

    else:
        print("Operacao invalida")
