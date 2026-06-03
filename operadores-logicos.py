pagar_imposto = 1200
salario = 1000
total_vendas = 10000
plr = 0.5 * total_vendas

def salario_final(plr):
    return salario + plr

salarioSomado = salario_final(plr)

print(salarioSomado)

def checarImposto(imposto, salarioChecado):
    print("Valor em que o imposto deve ser pago R$", imposto)
    print("Salário final do funcionário: R$", salarioChecado)
    if imposto <= salarioChecado:
        return "Deve pagar imposto"
    else:
        return "Não paga imposto"

print(checarImposto(pagar_imposto, salarioSomado))


