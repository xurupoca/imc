def FormatarValidar_Resposta(altura:str, peso:str) -> tuple:
    """
    Formata e valida a altura e o peso do usuário como Float.
    Caso contrario retorna None.
    """
    altura = altura.replace(',', '.').strip()
    peso = peso.replace(',', '.').strip()

    if altura.replace('.', '').isnumeric() and peso.replace('.', '').isnumeric():
        return (float(altura), float(peso))
    else:
        return None


def DefinirGrauObesidade(Valor:float) -> str:
    """
    Identifica o Grau de obesidade.
    Retorna uma string indicando
    """
    if Valor < 18.0:
        return "Baixo peso"
    elif Valor >= 18 and Valor <= 24.9:
        return "Peso adequado"
    elif Valor >= 25 and Valor <= 29.9:
        return "Sobrepeso"
    elif Valor >= 30 and Valor <= 34.9:
        return "Obesidade grau I"
    elif Valor >= 35.0 and Valor <= 39.9:
        return "Obesidade grau II"
    elif Valor >= 40.0:
        return "Obesidade grau III"

fechar = False
while fechar != True:
    print("-" * 100)
    print(f"{'Cálculadora do Indice de Massa Corporal':^100}")
    print("-" * 100)

    altura = input("Altura: ")
    peso = input("Peso: ")

    dados = FormatarValidar_Resposta(altura, peso)

    if dados != None:
        conta = dados[1] / (dados[0] * dados[0])
        
        print()
        print(f"IMC: {conta:^20.1f}")
        print(f"Resultado do Cálculo do seu IMC: {DefinirGrauObesidade(conta):^20}")
        break

    else:
        print("Informe digitos númericos!")