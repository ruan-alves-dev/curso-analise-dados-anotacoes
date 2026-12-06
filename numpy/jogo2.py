
import numpy as np


def colocar_peca(tabuleiro, linha, coluna, peca):
    """Coloca a peça do jogador na posição escolhida"""
    tabuleiro[linha][coluna] = peca


def verificar_vitoria(tabuleiro, peca):
    linhas = np.any(np.all(tabuleiro == peca, axis=1))
    colunas = np.any(np.all(tabuleiro == peca, axis=0))

    diagonais = (
        np.all(np.diag(tabuleiro) == peca)
        or np.all(np.diag(np.fliplr(tabuleiro)) == peca)
    )

    return linhas or colunas or diagonais


def imprimir_tabuleiro(tabuleiro):
    for linha in tabuleiro:
        print("|".join(str(x) if x != 0 else " " for x in linha))
        print("-" * 8)


def jogo():
    tabuleiro = np.zeros((3, 3), dtype=int)

    peca_atual = 1
    vencedor = False
    empate = False

    print("=== JOGO DA VELHA ===")
    print("Jogador 1: X")
    print("Jogador 2: O")

    while not vencedor and not empate:

        imprimir_tabuleiro(tabuleiro)

        peca = "X" if peca_atual == 1 else "O"

        print(f"\nVez do jogador {peca}")

        try:
            linha = int(input("Escolha a linha (0 a 2): "))
            coluna = int(input("Escolha a coluna (0 a 2): "))

        except ValueError:
            print("Digite apenas números!")
            continue

        if not (0 <= linha <= 2 and 0 <= coluna <= 2):
            print("Posição inválida! Escolha entre 0 e 2.")
            continue

        if tabuleiro[linha][coluna] != 0:
            print("Essa posição já está ocupada!")
            continue

        colocar_peca(tabuleiro, linha, coluna, peca_atual)

        if verificar_vitoria(tabuleiro, peca_atual):
            vencedor = True
            imprimir_tabuleiro(tabuleiro)
            print(f"\nParabéns! Jogador {peca} venceu!")

        elif np.all(tabuleiro != 0):
            empate = True
            imprimir_tabuleiro(tabuleiro)
            print("\nO jogo terminou em empate!")

        else:
            peca_atual = 2 if peca_atual == 1 else 1


jogo()
