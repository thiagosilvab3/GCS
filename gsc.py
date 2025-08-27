def ler_inteiro(mensagem):
    """Lê um número inteiro do usuário."""
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Por favor, digite um número inteiro válido.")

def calcular_media(lista):
    """Calcula a média de uma lista de números."""
    if not lista:
        return 0
    return sum(lista) / len(lista)

def mostrar_resultado(result):
    """Exibe o resultado formatado."""
    print(f"\nResultado: {result}")

def main():
    numeros = []
    print("Digite números para calcular a média. Digite 0 para sair.")
    
    while True:
        n = ler_inteiro("Número: ")
        if n == 0:
            break
        numeros.append(n)
    
    media = calcular_media(numeros)
    mostrar_resultado(media)

    # Exemplo de dicionário
    pessoa = {"nome": "Thiago", "idade": 25}
    print("\nInformações da pessoa:")
    for chave, valor in pessoa.items():
        print(f"{chave}: {valor}")

if __name__ == "__main__":
    main()