# Caderno de Estudos

## O que é

Aplicativo de terminal para criar, listar, buscar por texto ou tag e remover
anotações. Os dados são guardados em um arquivo JSON.

## Instalação

Na pasta do projeto, crie o ambiente virtual e instale as dependências:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Se ainda não existir `.env`, copie o arquivo de exemplo:

```powershell
Copy-Item .env.example .env
```

Use `.env` para configurações locais; não o envie ao GitHub.

## Como rodar

Na pasta do projeto, execute:

```powershell
.\.venv\Scripts\python.exe app.py
```

## Organização

```text
caderno-ia/
├── .venv/                    # Ambiente virtual local; ignorado pelo Git
├── .env                      # Configuração local; ignorado pelo Git
├── .env.example              # Modelo de configuração, sem segredos reais
├── .gitignore                # Arquivos que não devem ser publicados
├── README.md                 # Descrição, instalação, execução e organização
├── app.py                    # Ponto de entrada e menu
├── notas.json                # Dados locais, criado pelo app e ignorado pelo Git
├── requirements.txt          # Dependências Python
├── ruff.toml                 # Configuração do Ruff
└── caderno/                  # Regras das anotações e armazenamento
    ├── __init__.py           # Marca caderno como pacote Python
    ├── armazenamento.py      # Leitura e gravação do JSON
    └── notas.py              # Regras para adicionar, buscar e remover
```