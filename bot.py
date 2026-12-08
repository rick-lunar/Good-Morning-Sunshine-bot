import random
import re
from datetime import datetime, timezone, timedelta

fuso_brasilia = timezone(timedelta(hours=-3))
agora = datetime.now(fuso_brasilia)
data_formatada = agora.strftime("%d/%m/%Y às %H:%M:%S")
hora_atual = agora.hour

if 0 <= hora_atual < 6:
    periodo = "madrugada"
elif 6 <= hora_atual < 12:
    periodo = "manha"
elif 12 <= hora_atual < 18:
    periodo = "tarde"
else:
    periodo = "noite"

emojis_por_periodo = {
    "madrugada": ["🌙", "🦉", "🌌", "✨", "💻", "☕", "⚡", "🛸"],
    "manha": ["☀️", "🌞", "🌅", "🌻", "☕", "🚀", "✨", "🔋"],
    "tarde": ["🌤️", "🔥", "⚡", "💻", "🎯", "🚀", "💡", "🛠️"],
    "noite": ["🌆", "🌙", "✨", "💻", "🎧", "🌟", "🔋", "🚀"]
}

saudacoes_pt = {
    "madrugada": ["Boa madrugada, dev!", "Corujão ativo!", "Madrugada produtiva!", "Servidores acordados na madrugada!"],
    "manha": ["Bom dia!", "Novo dia no ar!", "Acordando os servidores!", "Manhã produtiva chegando!"],
    "tarde": ["Boa tarde!", "Seguindo firme na tarde!", "Check-in da tarde!", "Turno da tarde ativo!"],
    "noite": ["Boa noite!", "Check-in noturno!", "Codando à noite!", "Sistemas online nesta noite!"]
}

saudacoes_en = {
    "madrugada": ["Late night coding!", "Night owl mode on!", "Midnight pulse online!", "Waking up the night servers!"],
    "manha": ["Good morning, sunshine!", "Good morning, dev!", "Rise and grind!", "Fresh morning cycle!"],
    "tarde": ["Good afternoon, dev!", "Afternoon check-in!", "Keeping the afternoon momentum!", "Midday pulse active!"],
    "noite": ["Good evening, dev!", "Evening check-in complete!", "Night shift running smoothly!", "Systems live tonight!"]
}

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

dicas_pt = [
    "💡 **Dica Git:** Use `git status -s` para visualizar alterações de forma limpa e resumida.",
    "💡 **Dica Git:** Use `git commit --amend --no-edit` para adicionar arquivos esquecidos no último commit sem mudar a mensagem.",
    "💡 **Dica Git:** Use `git log --oneline --graph --all` para ver a árvore de branches direto no terminal.",
    "🐍 **Dica Python:** Use `enumerate(lista)` em vez de `range(len(lista))` para obter índice e valor juntos.",
    "🐍 **Dica Python:** Use `dict.get('chave', 'padrao')` para evitar erros de `KeyError` ao acessar dicionários.",
    "🐍 **Dica Python:** Use `pathlib.Path` no lugar de `os.path` para manipular caminhos de arquivos de forma moderna.",
    "💬 *\"Primeiro resolva o problema. Depois, escreva o código.\"* — John Johnson",
    "💬 *\"Código limpo sempre parece que foi escrito por alguém que se importa.\"* — Robert C. Martin",
    "💬 *\"Falar é fácil. Mostre-me o código.\"* — Linus Torvalds",
    "💬 *\"Simplicidade é pré-requisito para confiabilidade.\"* — Edsger W. Dijkstra"
]

dicas_en = [
    "💡 **Git Tip:** Use `git switch -c branch-name` as a cleaner alternative to `git checkout -b`.",
    "💡 **Git Tip:** Run `git pull --rebase` to keep your commit history linear and free of unnecessary merge commits.",
    "💡 **Git Tip:** Use `git stash -u` to temporarily save both tracked and untracked files.",
    "🐍 **Python Tip:** Use `zip()` to iterate over multiple lists in parallel cleanly.",
    "🐍 **Python Tip:** Use `collections.Counter` to count item frequencies in a list in one line.",
    "🐍 **Python Tip:** Use f-strings with `=` like `print(f'{var=}')` for instant debugging.",
    "💬 *\"First, solve the problem. Then, write the code.\"* — John Johnson",
    "💬 *\"Clean code always looks like it was written by someone who cares.\"* — Robert C. Martin",
    "💬 *\"Talk is cheap. Show me the code.\"* — Linus Torvalds",
    "💬 *\"Make it work, make it right, make it fast.\"* — Kent Beck"
]

emoji = random.choice(emojis_por_periodo[periodo])
usar_pt = random.choice([True, False])

if usar_pt:
    saudacao = random.choice(saudacoes_pt[periodo])
    frase = f"{emoji} {saudacao} {random.choice(incentivos_pt)} {random.choice(complementos_pt)}"
    destaque_rodada = random.choice(dicas_pt)
else:
    saudacao = random.choice(saudacoes_en[periodo])
    frase = f"{emoji} {saudacao} {random.choice(incentivos_en)} {random.choice(complementos_en)}"
    destaque_rodada = random.choice(dicas_en)

nova_linha = f"- **{data_formatada}** — {frase}\n"

linhas_existentes = []
contadores = {"madrugada": 0, "manha": 0, "tarde": 0, "noite": 0}
total_execucoes = 0

try:
    with open("README.md", "r", encoding="utf-8") as arquivo:
        conteudo = arquivo.read()
        linhas_existentes = [l + "\n" for l in conteudo.splitlines() if l.startswith("- **")]

        padroes_turno = {
            "madrugada": r"Midnight.*?\|\s*(\d+)\s*\|",
            "manha": r"Morning.*?\|\s*(\d+)\s*\|",
            "tarde": r"Afternoon.*?\|\s*(\d+)\s*\|",
            "noite": r"Night.*?\|\s*(\d+)\s*\|"
        }

        encontrou_tabela = False
        for chave, padrao in padroes_turno.items():
            match = re.search(padrao, conteudo)
            if match:
                contadores[chave] = int(match.group(1))
                encontrou_tabela = True

        if not encontrou_tabela and linhas_existentes:
            for linha in linhas_existentes:
                hora_match = re.search(r"às\s*(\d{2}):", linha)
                if hora_match:
                    h = int(hora_match.group(1))
                    if 0 <= h < 6:
                        contadores["madrugada"] += 1
                    elif 6 <= h < 12:
                        contadores["manha"] += 1
                    elif 12 <= h < 18:
                        contadores["tarde"] += 1
                    else:
                        contadores["noite"] += 1

        busca_total = re.search(r"Total de check-ins:\s*\*\*(\d+)\*\*", conteudo)
        if busca_total:
            total_execucoes = int(busca_total.group(1))
        else:
            total_execucoes = sum(contadores.values())
except FileNotFoundError:
    pass

contadores[periodo] += 1
total_execucoes = max(total_execucoes + 1, sum(contadores.values()))
base_percentual = sum(contadores.values()) or 1

def gerar_barra(qtd, total, tamanho=15):
    proporcao = qtd / total
    cheios = round(proporcao * tamanho)
    vazios = tamanho - cheios
    pct = round(proporcao * 100)
    return f"`{'█' * cheios}{'░' * vazios}` {pct}%"

tabela_atividade = (
    "### 📊 Activity by Shift\n\n"
    "| Shift | Time | Executions | Distribution |\n"
    "| :--- | :---: | :---: | :--- |\n"
    f"| 🌙 Midnight | 00h – 05h | {contadores['madrugada']} | {gerar_barra(contadores['madrugada'], base_percentual)} |\n"
    f"| ☀️ Morning | 06h – 11h | {contadores['manha']} | {gerar_barra(contadores['manha'], base_percentual)} |\n"
    f"| 🌤️ Afternoon | 12h – 17h | {contadores['tarde']} | {gerar_barra(contadores['tarde'], base_percentual)} |\n"
    f"| 🌆 Night | 18h – 23h | {contadores['noite']} | {gerar_barra(contadores['noite'], base_percentual)} |\n\n"
)

linhas_atualizadas = ([nova_linha] + linhas_existentes)[:10]

url_base = "https://img.shields.io/badge/"
badge_status = f"![Status]({url_base}Status-Online-brightgreen?style=flat-square)"
badge_checkins = f"![Check-ins]({url_base}Check--ins-{total_execucoes}-orange?style=flat-square)"
badge_freq = f"![Frequency]({url_base}Frequency-1h-blue?style=flat-square)"

cabecalho = (
    "# ☀️ Good Morning Sunshine Bot\n\n"
    f"{badge_status} {badge_checkins} {badge_freq}\n\n"
    f"Total of check-ins: **{total_execucoes}** | Last update: **{data_formatada}**\n\n"
    f"> {destaque_rodada}\n\n"
    f"{tabela_atividade}"
    "### 🕒 Last 10 Executions:\n\n"
)

with open("README.md", "w", encoding="utf-8") as arquivo:
    arquivo.write(cabecalho + "".join(linhas_atualizadas))
