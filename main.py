from armazenamento import carregar_jogos, salvar_jogos
from validacoes import ler_inteiro

def adicionar_jogo(jogos: list[dict]) -> None:
    titulo = input("titulo: \n")
    dev = input("dev: \n")
    horas = ler_inteiro("horas: \n", minimo=0)
    zerado = input("concluido(1 ou 0): \n") == "1"
    jogo = {
        "titulo": titulo,
        "dev": dev,
        "horas": horas,
        "status": zerado 
    }
    jogos.append(jogo)
    salvar_jogos(jogos)       
    print("jogo adicionado com sucesso! \n")

def listar_jogos(jogos: list[dict]) -> None:
    if not jogos:
        print("nenhum jogo cadastrado!")
        return
    for numero, jogo in enumerate(jogos, start=1):
        if jogo['status']:
            status_legivel = "zerado!"
        else:
            status_legivel = "em andamento."
        print(f"{numero}. {jogo['titulo']} - {jogo['dev']}, {jogo['horas']}h, {status_legivel} \n")

def listar_devs(jogos: list[dict]) -> None:
    dev_unicos = set()
    if not jogos:
        print("nenhum jogo cadastrado!")
        return
    for jogo in jogos:
        dev_unicos.add(jogo["dev"])
    print(f"{len(dev_unicos)} devs únicos: {dev_unicos}")

def alterar_horas(jogos: list[dict]) -> None:
    if not jogos:
        print("nenhum jogo foi cadastrado! \n")
        return
    listar_jogos(jogos)
    jogo_alterado = ler_inteiro("qual jogo? \n", minimo=1, maximo=len(jogos))
    horas_novas = ler_inteiro("quantas horas jogadas no total? \n", minimo=0)
    jogos[jogo_alterado - 1]["horas"] = horas_novas
    salvar_jogos(jogos)
    print("horas alteradas com sucesso! \n")

def alterar_status(jogos: list[dict]) -> None:
    if not jogos:
        print("nenhum jogo foi cadastrado!")
        return
    listar_jogos(jogos)
    jogo_alterado = ler_inteiro("qual jogo deseja marcar como zerado? \n", minimo=1, maximo=len(jogos))
    jogos[jogo_alterado - 1]["status"] = True
    salvar_jogos(jogos)
    print("status do jogo alterado com sucesso!")

jogos = carregar_jogos()
opcoes_validas = ("0","1","2","3","4","5")
while True:
    opcao = input("qual opção deseja? \n 1 - adicionar jogo \n 2 - alterar horas jogadas \n 3 - marcar jogo como zerado \n 4 - mostrar lista de jogos \n 5 - mostrar desenvolvedores únicos \n 0 - sair \n")
    if opcao not in opcoes_validas:
        print("opção inválida!")
        continue
    elif opcao == "0":
        break
    elif opcao == "1":
        adicionar_jogo(jogos)

    elif opcao == "2":
        alterar_horas(jogos)

    elif opcao == "3":
        alterar_status(jogos)

    elif opcao == "4":
        listar_jogos(jogos)
    elif opcao == "5":
        listar_devs(jogos)