# Aplicação de Dicionários: Lista de Dicionários
clientes = [
    {"nome": "Pedro Santos", "idade": 30},
    {"nome": "Maria Mattos", "idade": 24},
    {"nome": "Bianca Costa", "idade": 27},
    {"nome": "Antônio Pereira", "idade": 42},
    {"nome": "Camila de Freitas", "idade": 19},
    {"nome": "Débora Peixoto", "idade": 25},
]

# operações de inserção, remoção seguem os mesmos métodos das listas
clientes.append({"nome": "Francisco Cardoso", "idade": 38})

clientes.pop(1)  # remove a Maria (1)

# Exibição dos elementos da lista
print(clientes[0])

print(clientes[0]["nome"])

# formas de percorrer a lista de dicionários
for num, cliente in enumerate(clientes, start=1):
    print(f"{num}º Cliente: {cliente['nome']} - {cliente['idade']} anos")
    
# formas de ordenar/classificar os elementos da lista
# lambda: forma de declarar funções anônimas em Python
# semelhante as arrow functions ( () => {} ) do JavaScript
clientes2 = sorted(clientes, key=lambda cliente: cliente['nome'])

print("-"*40)

for num, cliente in enumerate(clientes2, start=1):
    print(f"{num}º Cliente: {cliente['nome']} - {cliente['idade']} anos")

# Em ordem decrescente de idade
clientes3 = sorted(clientes, key=lambda cliente: cliente['idade'], 
                   reverse=True)

print("-"*40)

for num, cliente in enumerate(clientes3, start=1):
    print(f"{num}º Cliente: {cliente['nome']} - {cliente['idade']} anos")

# Filtros: com for "tradicional"
print("="*40)
print("Clientes Até 30 anos")
print("-"*40)

for num, cliente in enumerate(clientes, start=1):
    if cliente['idade'] <= 30:
        print(f"{num}º Cliente: {cliente['nome']} - {cliente['idade']} anos")

# Filtros: com list comprehension
print("="*40)
print("Clientes Acima de 30 anos")
print("-"*40)

clientes4 = [x for x in clientes if x['idade'] > 30]

for num, cliente in enumerate(clientes4, start=1):
    print(f"{num}º Cliente: {cliente['nome']} - {cliente['idade']} anos")

print("*"*40)
print(f"{len(clientes4)} clientes acima de 30 anos")
