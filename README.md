# gerenciador-jogos

Gerenciador de biblioteca de jogos via terminal (CLI) desenvolvido em Python, com persistência automática dos dados em arquivo JSON local (`jogos.json`).

## Funcionalidades

- **Adicionar jogo:** cadastra título, desenvolvedor, horas jogadas e status (concluído ou em andamento).
- **Alterar horas jogadas:** atualiza o total de horas de um jogo já cadastrado.
- **Marcar jogo como zerado:** altera o status do jogo para concluído.
- **Listar jogos:** exibe todos os jogos salvos com desenvolvedor, horas e status atual.
- **Listar desenvolvedores únicos:** mostra quantos e quais desenvolvedores distintos existem na biblioteca.
- **Persistência em JSON:** carrega os jogos salvos ao iniciar e grava cada alteração automaticamente em `jogos.json`.

## Estrutura do Projeto

O projeto está dividido em 3 módulos principais:

- `main.py` — ponto de entrada da aplicação; contém o menu interativo no terminal e as funções de cada ação.
- `armazenamento.py` — funções responsáveis por carregar e salvar os dados no arquivo `jogos.json` (`carregar_jogos` e `salvar_jogos`).
- `validacoes.py` — validação de entradas numéricas com tratamento de erros (`ler_inteiro`).

## Como Executar

1. **Pré-requisito:** ter o **Python 3** instalado na máquina.
2. Clone o repositório e entre na pasta do projeto:

```powershell
git clone https://github.com/zaionsz/gerenciador-jogos.git
cd gerenciador-jogos
```

3. *(Opcional)* Crie e ative um ambiente virtual:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

4. Execute o programa:

```powershell
python main.py
```

*(Na primeira vez que um jogo for salvo, o arquivo `jogos.json` será criado automaticamente na pasta do projeto.)*