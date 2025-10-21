"""Programa para somar oito números e calcular a média."""

def ler_numeros(quantidade=8):
    """Solicita ao usuário que digite uma quantidade fixa de números."""
    numeros = []
    for indice in range(1, quantidade + 1):
        while True:
            try:
                entrada = input(f"Digite o {indice}º número: ")
                numero = float(entrada.replace(",", "."))
                numeros.append(numero)
                break
            except ValueError:
                print("Entrada inválida. Digite um número válido.")
    return numeros

def calcular_soma_e_media(numeros):
    total = sum(numeros)
    media = total / len(numeros) if numeros else 0
    return total, media

def main():
    numeros = ler_numeros()
    total, media = calcular_soma_e_media(numeros)
    print(f"Soma: {total}")
    print(f"Média: {media}")

if __name__ == "__main__":
    main()
