nome = input('Digite seu nome? ')
vendas = int(input('Digite seu número de vendas? '))
total_vendas = float(input('Digite seu total de vendas? '))

comissao = vendas * 150
comissao_final = float((total_vendas * 0.03))
salary = 1800
final_salary = salary + comissao + comissao_final

print('Seu salário final é ', final_salary)
