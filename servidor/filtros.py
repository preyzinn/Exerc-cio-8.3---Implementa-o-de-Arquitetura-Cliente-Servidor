from servidor.livros import *

import random


def filtrar_autors(lista, autors):
    resultado = []
    for livro in lista:
        if autors.lower() in livro["autor"].lower():
            resultado.append(livro)
    return resultado


def filtrar_ano(lista, ano):
    resultado = []
    for livro in lista:
        if livro["ano"] == int(ano):
            resultado.append(livro)
    return resultado

def aleatorio():
    livro = random.choice(biblioteca)
    return livro

#adasd
def filtrar_titulo(lista, titulo):
    resultado = []
    for livro in lista:
        if titulo.lower() in livro["titulo"].lower():
            resultado.append(livro)
    return resultado


def filtrar():
    livros_filtrados = biblioteca

    while True:
        filtro = input("Titulo;Ano;Autor")

        if filtro == "Autor":
            autor = input("Autor: ")
            livros_filtrados = filtrar_autors(livros_filtrados, autor)

        elif filtro == "Titulo":
            titulo = input("Titulo: ")
            livros_filtrados = filtrar_titulo(livros_filtrados, titulo)

        elif filtro == "Ano":
            ano = input("Ano: ")
            livros_filtrados = filtrar_ano(livros_filtrados, ano)

        elif filtro == "r":
            livros_filtrados = biblioteca
            print("Filtros resetados!")

        elif filtro == "q":
            break

        else:
            print("Opção inválida")


        # chat gpt goat fez pra mim a formatacao
        print("\nResultado atual:")
        if not livros_filtrados:
            print("Nenhum livro encontrado.")
        else:
            for livro in livros_filtrados:
                print(f'{livro["titulo"]} - {livro["autor"]} ({livro["ano"]})')

        print("-" * 30)

# eu tava chamando so filtrar e tava dando errado e o chat falou pra colocar assim sla pq mas agora funciona =D
if __name__ == "__main__":
    filtrar()