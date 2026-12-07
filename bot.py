import random
from datetime import datetime, timezone, timedelta

fuso_brasilia = timezone(timedelta(hours=-3))
agora = datetime.now(fuso_brasilia)
data_formatada = agora.strftime("%d/%m/%Y às %H:%M:%S")

emojis = ["☀️", "🌞", "✨", "🚀", "🌻", "⚡", "🔥", "💻", "☕", "🌟"]

saudacoes = [
    "Good morning, sunshine!",
    "Bom dia!",
    "Olá, mundo!",
    "Mais um ciclo começando!",
    "Bora pra cima!",
    "Good morning, dev!",
    "Acordando os servidores!",
    "Novo dia no ar!",
    "Salve!",
    "Check-in realizado!"
]

incentivos = [
    "Que o café esteja forte",
    "Foco total nos objetivos",
    "Consistência é o segredo",
    "Pequenos passos geram grandes resultados",
    "Mais um dia evoluindo no código",
    "Energia lá em cima hoje",
    "Mantendo o ritmo constante",
    "Produtividade no máximo",
    "Ideias novas saindo do papel",
    "Seguindo firme na jornada"
]

complementos = [
    "e o código rode sem nenhum bug.",
    "para construir projetos incríveis.",
    "um commit de cada vez.",
    "com muita criatividade e café.",
    "transformando café em linhas de código.",
    "superando cada desafio técnico.",
    "mantendo a streak sempre ativa.",
    "aprendendo algo novo hoje.",
    "com foco e determinação.",
    "deixando tudo funcionando perfeitamente."
]

frase = f"{random.choice(emojis)} {random.choice(saudacoes)} {random.choice(incentivos)} {random.choice(complementos)}"
nova_linha = f"- **{data_formatada}** — {frase}\n"

try:
    with open("README.md", "r", encoding="utf-8") as arquivo:
        linhas_existentes = [l for l in arquivo.readlines() if l.startswith("- **")]
except FileNotFoundError:
    linhas_existentes = []

linhas_existentes.append(nova_linha)
ultimas_10 = linhas_existentes[-10:]

cabecalho = (
    "# ☀️ Good Morning Sunshine Bot\n\n"
    "Registro automático das últimas 10 execuções:\n\n"
)

with open("README.md", "w", encoding="utf-8") as arquivo:
    arquivo.write(cabecalho + "".join(ultimas_10))
