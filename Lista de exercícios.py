#Atividade de algoritmo e programação - Engenharia de Software
#Aluno: Murillo Oliveira Da Cunha / RA: 2612391
#QUESTÃO 1 – Controle de Consumo de Água

consumo = float(input("Digite o consumo de água em metros cúbicos: "))

while consumo <= 0:
        print("Consumo inválido. Digite um valor positivo ou maior que zero.")
        consumo = float(input("Digite o consumo de água em metros cúbicos: "))
if consumo <= 10:
    valor = 20
elif consumo >= 11 and consumo <= 20:
    valor = 20 + (consumo - 10) * 2.5
elif consumo > 20:
    valor = 20 + (10 * 2.5) + (consumo - 20) * 3.5
print("O valor a ser pago é: R$ {:.2f}".format(valor))  

print("Próximo exercício...")
#QUESTÃO 2 – Sistema de Avaliação Acadêmica

nota = float(input("Digite a nota do aluno (0.0 a 10.0): "))
while nota < 0.0 or nota > 10.0:
    print("Nota inválida. Digite uma nota entre 0.0 e 10.0.")
    nota = float(input("Digite a nota do aluno (0.0 a 10.0): "))
if nota >= 7.0:
    print("Aluno aprovado!")
elif nota >= 5.0 and nota < 6.9:
    print("Aluno em recuperação!")
else:
    print("Aluno reprovado!")
print("A nota do aluno foi: {:.2f}".format(nota))

print("Próximo exercício...")
#QUESTÃO 3 – Controle de Estoque

total = 0
maior = 0
produto = ""

while True:
    nome = input("Produto (ou 'sair'): ")
    if nome.lower() == "sair":
        break
    quantidade = int(input("Quantidade: "))
    total += 1
    if quantidade > maior:
        maior = quantidade
        produto = nome
print("Total de produtos: {}".format(total))
if total > 0:
    print("Maior estoque: {} ({})".format(produto, maior))

print("Próximo exercício...")

#QUESTÃO 4 – Simulador de Caixa Eletrônico

saque = float(input("Digite o valor do saque: "))
while saque <= 0 or saque % 10 != 0:
    print("Valor inválido. Digite um valor positivo e múltiplo de 10.")
    saque = float(input("Digite o valor do saque: "))
    print("Notas disponíveis: R$ 100, R$ 50, R$ 20, R$ 10")
n100 = int(saque // 100)
resto = saque % 100
n50 = int(resto // 50)
resto = resto % 50
n20 = int(resto // 20)
resto = resto % 20  
n10 = int(resto // 10)
print("Notas sacadas:")
if n100 > 0:
    print("R$ 100: {}".format(n100))
if n50 > 0:
    print("R$ 50: {}".format(n50))
if n20 > 0:
    print("R$ 20: {}".format(n20))
if n10 > 0:
    print("R$ 10: {}".format(n10))

print("Próximo exercício...")
#QUESTÃO 5 – Sistema de Controle de Vendas

total_vendas = 0
while True:
    valor = float(input("Valor da venda (ou 0 para encerrar as vendas do dia): "))
    if valor == 0:
        break
    total_vendas += valor
print("Total de vendas: R$ {}".format(total_vendas))

forma_pagamento = input("Forma de pagamento (dinheiro/cartão): ")
while forma_pagamento.lower() not in ["dinheiro", "cartão"]:
    forma_pagamento = input("Forma de pagamento inválida. Digite 'dinheiro' ou 'cartão': ")
if forma_pagamento.lower() == "dinheiro":
    print("Pagamento em dinheiro. Total a pagar: R$ {}".format(total_vendas))
elif forma_pagamento.lower() == "cartão":
    print("Pagamento com cartão. Total a pagar: R$ {}".format(total_vendas))

media_vendas = total_vendas / 1
print("Média de vendas: R$ {}".format(media_vendas))
total_vendas_dia = total_vendas
print("Total de vendas do dia: R$ {}".format(total_vendas_dia))

