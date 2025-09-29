import csv

# lista de dicionários com os jogadores do brasileirao
jogadores = []

# lê os dados do arquivo e 'joga' na lista de dicionários
with open("BRA_players.csv", mode="r") as arq:
    dados_csv = csv.DictReader(arq)
    for linha in dados_csv:
        jogadores.append(linha)


def titulo(texto, simbolo="-"):
    print()
    print(texto.upper())
    print(simbolo*50)

def top10_clubes ():
    titulo("Top 10 clubes mais valiosos")

def top10_idades():
    titulo("Média de Idade e Mais Idosos")
    
def compara_times():
    titulo("Passageiros por Classe")

def pesquisa():
    titulo("Passageiros por Classe")

def analise_idade():
    titulo("Passageiros por Classe")

while True:
    titulo("jogadores e clubes do brasileirão 2025")    
    print("1. Top 10 clubes mais valiosos")
    print("2. Top 10 idades (jovens/Experientes) ")
    print("3. Comparar 2 clubes  (média de idade e soma dos valores dos jogadores) ")
    print("4. Pesquisar jogador")
    print("5. Analisar por Idade (ler idade, mostraros clubes que possuem jogadores com esta idade e quais clubes não possuem)")
    print("6. Finalizar")
    opcao = int(input("Opção: "))
    if opcao == 1:
        top10_clubes()
    elif opcao == 2:
        top10_idades()
    elif opcao == 3:
        compara_times()
    elif opcao == 4:
        pesquisa()
    elif opcao == 5:
        analise_idade()
    else:
        break
        