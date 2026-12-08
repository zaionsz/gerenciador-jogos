import json

try:
    with open("jogos.json", "r", encoding="utf-8") as arquivo:
        jogos = json.load(arquivo)
except (FileNotFoundError, json.JSONDecodeError):
    jogos = []

opcoes_validas = ("0","1","2","3","4","5")
while True:
    opcao = input("qual opção deseja? \n 1 - adicionar jogo \n 2 - alterar horas jogadas \n 3 - marcar jogo como zerado \n 4 - mostrar lista de jogos \n 5 - mostrar desenvolvedores únicos \n 0 - sair \n")
    if opcao not in opcoes_validas:
        print("opção inválida!")
        continue
    elif opcao == "0":
        break
    elif opcao == "1":
        titulo = input("titulo: \n")
        dev = input ("dev: \n")
        while True:
            try:
                horas = int(input("horas: \n"))
                if 0 <= horas:
                    break
                else:
                    print("digite um número válido! \n")
            except ValueError:
                print("digite um número válido! \n")
        zerado = input("concluido(1 ou 0): \n") == "1"
        jogo = {
            "titulo": titulo,
            "dev": dev,
            "horas": horas,
            "status": zerado 
        }
        jogos.append(jogo)
        with open ("jogos.json", "w", encoding="utf-8") as arquivo:
            json.dump(jogos, arquivo, indent=2, ensure_ascii=False)
        print("jogo adicionado com sucesso! \n")
    elif opcao == "2":
        if not jogos:
            print("nenhum jogo foi cadastrado! \n")
            continue
        for numero, jogo in enumerate(jogos, start=1):
            print(f"{numero}. {jogo['titulo']} - {jogo['horas']}\n")
        while True:
            try:
                jogo_alterado = int(input("qual jogo deseja alterar (pelo número)? \n"))
                if 1 <= jogo_alterado <= len(jogos):
                    break
                else: 
                    print("jogo inválido! \n")
            except ValueError:
                print("digite um jogo válido! \n")
        while True:
            try:
                horas_novas = int(input("quantas horas foram jogadas no total? \n"))
                if 0 <= horas_novas:
                    break
                else:
                    print("digite horas válidas! \n")
            except ValueError:
                print("digite horas válidas! \n")
        jogos[jogo_alterado - 1]["horas"] = horas_novas
        with open("jogos.json", "w", encoding="utf-8") as arquivo:
            json.dump(jogos, arquivo, indent=2, ensure_ascii=False)
        print("horas alteradas com sucesso! \n")
    elif opcao == "3":
        if not jogos:
            print("nenhum jogo foi cadastrado!")
            continue
        for numero, jogo in enumerate(jogos, start=1):
            if jogo['status']:
                status_legivel = "zerado!"
            else:
                status_legivel = "em andamento"
            print(f"{numero}. {jogo['titulo']} - {status_legivel}\n")

        while True:
            try: 
                jogo_alterado = int(input("qual jogo deseja alterar o status(pelo número)? \n"))
                if 1 <= jogo_alterado <= len(jogos):
                    break
                else:
                    print("jogo inválido! \n")
            except ValueError:
                print("digite um jogo válido!")
        jogos[jogo_alterado - 1]["status"] = True
        with open("jogos.json", "w", encoding="utf-8") as arquivo:
            json.dump(jogos, arquivo, indent=2, ensure_ascii=False)
        print("status do jogo alterado com sucesso!")

    elif opcao == "4":
        if not jogos:
            print("nenhum jogo cadastrado!")
            continue
        for numero, jogo in enumerate(jogos, start=1):
            if jogo['status']:
                status_legivel = "zerado!"
            else:
                status_legivel = "em andamento"
            print(f"{numero}. {jogo['titulo']} - {jogo['dev']}, {jogo['horas']}h, {status_legivel} \n")
    elif opcao == "5":
        dev_unicos = set()
        if not jogos:
            print("nenhum jogo cadastrado!")
            continue
        for jogo in jogos:
            dev_unicos.add(jogo["dev"])
        print(f"{len(dev_unicos)} devs únicos: {dev_unicos}")
