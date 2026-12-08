import random
from datetime import datetime, timezone, timedelta

fuso_brasilia = timezone(timedelta(hours=-3))
agora = datetime.now(fuso_brasilia)
data_formatada = agora.strftime("%d/%m/%Y às %H:%M:%S")

emojis = [
    "☀️", "🌞", "✨", "🚀", "🌻", "⚡", "🔥", "💻", "☕", "🌟",
    "🌅", "💡", "🛠️", "🎯", "🔋", "🌈", "🦾", "📡", "🍀", "🎉"
]

saudacoes_pt = [
    "Bom dia!",
    "Olá, mundo!",
    "Mais um ciclo começando!",
    "Bora pra cima!",
    "Acordando os servidores!",
    "Novo ciclo no ar!",
    "Salve, dev!",
    "Check-in realizado!",
    "Sistemas online!",
    "Hora de codar!",
    "Mais uma rodada ativa!",
    "Passando para atualizar!",
    "Bot na área!",
    "Energia renovada!"
]

incentivos_pt = [
    "Que o café esteja forte",
    "Foco total nos objetivos",
    "Consistência é o segredo",
    "Pequenos passos geram grandes resultados",
    "Mais um momento evoluindo no código",
    "Energia lá em cima",
    "Mantendo o ritmo constante",
    "Produtividade no máximo",
    "Ideias novas saindo do papel",
    "Seguindo firme na jornada",
    "A disciplina constrói o futuro",
    "Cada linha escrita conta",
    "O progresso não para",
    "Mente afiada e código limpo"
]

complementos_pt = [
    "e o código rode sem nenhum bug.",
    "para construir projetos incríveis.",
    "um commit de cada vez.",
    "com muita criatividade e café.",
    "transformando café em linhas de código.",
    "superando cada desafio técnico.",
    "mantendo a streak sempre ativa.",
    "aprendendo algo novo.",
    "com foco e determinação.",
    "deixando tudo funcionando perfeitamente.",
    "sem medo de refatorar.",
    "fazendo acontecer no GitHub.",
    "impulsionando novos projetos.",
    "com alta performance."
]

saudacoes_en = [
    "Good morning, sunshine!",
    "Hello, world!",
    "New cycle starting!",
    "Let's crush it!",
    "Good morning, dev!",
    "Waking up the servers!",
    "Systems are live!",
    "Check-in complete!",
    "Rise and grind!",
    "Time to ship code!",
    "Another hour, another commit!",
    "Bot reporting for duty!",
    "Fresh pulse online!",
    "Ready to build!"
]

incentivos_en = [
    "May your coffee be strong",
    "Full focus on the goals",
    "Consistency is the key",
    "Small steps lead to big results",
    "Leveling up the codebase",
    "High energy today",
    "Keeping the momentum going",
    "Maximum productivity mode",
    "Turning fresh ideas into reality",
    "Staying steady on the journey",
    "Discipline builds greatness",
    "Every single commit matters",
    "Progress never sleeps",
    "Sharp mind and clean code"
]

complementos_en = [
    "and your code run with zero bugs.",
    "to build amazing projects.",
    "one commit at a time.",
    "with plenty of creativity and coffee.",
    "turning caffeine into clean code.",
    "overcoming every technical challenge.",
    "keeping the GitHub streak alive.",
    "learning something new every day.",
    "with focus and determination.",
    "keeping everything running smoothly.",
    "ready to deploy anytime.",
    "making things happen.",
    "pushing boundaries in tech.",
    "at peak performance."
]

if random.choice([True, False]):
    frase = f"{random.choice(emojis)} {random.choice(saudacoes_pt)} {random.choice(incentivos_pt)} {random.choice(complementos_pt)}"
else:
    frase = f"{random.choice(emojis)} {random.choice(saudacoes_en)} {random.choice(incentivos_en)} {random.choice(complementos_en)}"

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
