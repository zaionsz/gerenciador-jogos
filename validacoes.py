def ler_inteiro(mensagem: str, erro: str = "digite um número válido!", minimo: int = 0, maximo: int | None = None) -> int:
    while True:
        try:
            numero = int(input(mensagem))
            if numero < minimo:
                print(erro)
            elif maximo is not None and numero > maximo:
                print(erro)
            else:
                return numero
        except ValueError:
            print(erro)