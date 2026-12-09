import json

def carregar_jogos(caminho: str = "jogos.json") -> list[dict]:
    try:
        with open(caminho, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def salvar_jogos(jogos: list[dict], caminho: str = "jogos.json") -> None:
    with open(caminho, "w", encoding="utf-8") as arquivo:
        json.dump(jogos, arquivo, indent=2, ensure_ascii=False)