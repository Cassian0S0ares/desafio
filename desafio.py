def resultado(diminui):
    if diminui == "pedra tesoura" or diminui == "pedra lagarto":
        return f"Caso #{i + 1}: Bazinga!"
    elif diminui == "papel pedra" or diminui == "papel spock":
        return f"Caso #{i + 1}: Bazinga!"
    elif diminui == "tesoura papel" or diminui == "tesoura lagarto":
        return f"Caso #{i + 1}: Bazinga!"
    elif diminui == "lagarto papel" or diminui == "lagarto spock":
        return f"Caso #{i + 1}: Bazinga!"
    elif diminui == "spock pedra" or diminui == "spock tesoura":
        return f"Caso #{i + 1}: Bazinga!"
    elif diminui == "tesoura pedra" or diminui == "lagarto pedra":
        return f"Caso #{i + 1}: Raj trapaceou!"
    elif diminui == "pedra papel" or diminui == "spock papel":
        return f"Caso #{i + 1}: Raj trapaceou!"
    elif diminui == "papel tesoura" or diminui == "spock tesoura":
        return f"Caso #{i + 1}: Raj trapaceou!"
    elif diminui == "pedra spock" or diminui == "tesoura spock":
        return f"Caso #{i + 1}: Raj trapaceou!"
    elif diminui == "papel lagarto" or diminui == "spock lagarto":
        return f"Caso #{i + 1}: Raj trapaceou!"
    elif diminui == "pedra pedra" or diminui == "papel papel" or diminui == "tesoura tesoura" or diminui == "lagarto lagarto" or diminui == "spock spock":
        return f"Caso #{i + 1}: De novo!"
    else:
        return f"Caso #{i + 1}: Escolha algo entre as 5 opções que são (Pedra, Papel, Tesoura, Lagarto ou Spock)"


print("Bem vindo ao Pedra,Papel,Tesoura,Lagarto e Spock!")
vezes = int(input("Digite o número de vezes que o jogo vai ser realizado: "))
if vezes <= 100:
    for i in range(vezes):
        escolhas = input("Digite as escolhas dos jogadores (Pedra, Papel, Tesoura, Lagarto ou Spock): ").split()
        diminui = escolhas[0].lower() + " " + escolhas[1].lower()
        print(resultado(diminui))
else:
    print("Coloca um valor menor do que 100, se não a gente vai passar o dia aqui")