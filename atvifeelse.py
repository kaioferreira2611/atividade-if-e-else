def exercicio_1():
    numero = float(input("Exercício 1 - Digite um número: "))
    if numero > 0:
        print("Positivo")
    else:
        print("Não é positivo")

def exercicio_2():
    numero = int(input("Exercício 2 - Digite um número: "))
    if numero % 2 == 0:
        print("Par")
    else:
        print("Ímpar")

def exercicio_3():
    numero1 = float(input("Exercício 3 - Digite o primeiro número: "))
    numero2 = float(input("Digite o segundo número: "))
    if numero1 > numero2:
        print(f"O maior número é: {numero1}")
    else:
        print(f"O maior número é: {numero2}")

def exercicio_4():
    nota = float(input("Exercício 4 - Digite a nota do aluno: "))
    if nota >= 6:
        print("Aprovado")
    else:
        print("Reprovado")

def exercicio_5():
    senha = input("Exercício 5 - Digite a senha: ")
    if senha == "1234":
        print("Acesso permitido")
    else:
        print("Acesso negado")

def exercicio_6():
    idade = int(input("Exercício 6 - Digite a idade: "))
    if idade >= 0 and idade <= 12:
        print("Criança")
    elif idade >= 13 and idade <= 17:
        print("Adolescente")
    else:
        print("Adulto")

def exercicio_7():
    letra = input("Exercício 7 - Digite uma letra: ").lower()
    if letra in ['a', 'e', 'i', 'o', 'u']:
        print("Vogal")
    else:
        print("Consoante")

def exercicio_8():
    valor = float(input("Exercício 8 - Digite o valor da compra: "))
    if valor > 100:
        valor_com_desconto = valor * 0.9
        print(f"Valor com 10% de desconto: R${valor_com_desconto:.2f}")
    else:
        print(f"Valor sem desconto: R${valor:.2f}")

def exercicio_9():
    lado1 = float(input("Exercício 9 - Digite o primeiro lado: "))
    lado2 = float(input("Digite o segundo lado: "))
    lado3 = float(input("Digite o terceiro lado: "))
    if lado1 + lado2 > lado3 and lado1 + lado3 > lado2 and lado2 + lado3 > lado1:
        print("Pode formar um triângulo")
    else:
        print("Não pode formar um triângulo")

def exercicio_10():
    dia = int(input("Exercício 10 - Digite um número de 1 a 7: "))
    if dia == 1:
        print("Domingo")
    elif dia == 2:
        print("Segunda-feira")
    elif dia == 3:
        print("Terça-feira")
    elif dia == 4:
        print("Quarta-feira")
    elif dia == 5:
        print("Quinta-feira")
    elif dia == 6:
        print("Sexta-feira")
    elif dia == 7:
        print("Sábado")
    else:
        print("Número inválido")

# Função principal para rodar todos os exercícios
def main():
    exercicio_1()
    exercicio_2()
    exercicio_3()
    exercicio_4()
    exercicio_5()
    exercicio_6()
    exercicio_7()
    exercicio_8()
    exercicio_9()
    exercicio_10()

if __name__ == "__main__":
    main()
