import random
import re
from datetime import datetime, timezone, timedelta
from html import escape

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
    "noite": ["🌆", "🌙", "✨", "💻", "🎧", "🌟", "🔋", "🚀"],
}

saudacoes_pt = {
    "madrugada": [
        "Boa madrugada, dev!",
        "Corujão ativo!",
        "Madrugada produtiva!",
        "Servidores acordados na madrugada!",
    ],
    "manha": [
        "Bom dia!",
        "Novo dia no ar!",
        "Acordando os servidores!",
        "Manhã produtiva chegando!",
    ],
    "tarde": [
        "Boa tarde!",
        "Seguindo firme na tarde!",
        "Check-in da tarde!",
        "Turno da tarde ativo!",
    ],
    "noite": [
        "Boa noite!",
        "Check-in noturno!",
        "Codando à noite!",
        "Sistemas online nesta noite!",
    ],
}

saudacoes_en = {
    "madrugada": [
        "Late night coding!",
        "Night owl mode on!",
        "Midnight pulse online!",
        "Waking up the night servers!",
    ],
    "manha": [
        "Good morning, sunshine!",
        "Good morning, dev!",
        "Rise and grind!",
        "Fresh morning cycle!",
    ],
    "tarde": [
        "Good afternoon, dev!",
        "Afternoon check-in!",
        "Keeping the afternoon momentum!",
        "Midday pulse active!",
    ],
    "noite": [
        "Good evening, dev!",
        "Evening check-in complete!",
        "Night shift running smoothly!",
        "Systems live tonight!",
    ],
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
    "Mente afiada e código limpo",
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
    "com alta performance.",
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
    "Sharp mind and clean code",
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
    "at peak performance.",
]

dicas_pt = [
    "💡 **Dica Git:** Use `git status -s` para visualizar alterações de forma limpa e resumida.",
    "💡 **Dica Git:** Use `git commit --amend --no-edit` para adicionar arquivos esquecidos no último commit.",
    "💡 **Dica Git:** Use `git log --oneline --graph --all` para ver a árvore de branches no terminal.",
    "🐍 **Dica Python:** Use `enumerate(lista)` em vez de `range(len(lista))` para obter índice e valor.",
    "🐍 **Dica Python:** Use `dict.get('chave', 'padrao')` para evitar erros de `KeyError`.",
    "🐍 **Dica Python:** Use `pathlib.Path` no lugar de `os.path` para manipular caminhos de arquivos.",
    '💬 *"Primeiro resolva o problema. Depois, escreva o código."* — John Johnson',
    '💬 *"Código limpo sempre parece que foi escrito por alguém que se importa."* — Robert C. Martin',
    '💬 *"Falar é fácil. Mostre-me o código."* — Linus Torvalds',
    '💬 *"Simplicidade é pré-requisito para confiabilidade."* — Edsger W. Dijkstra',
]

dicas_en = [
    "💡 **Git Tip:** Use `git switch -c branch-name` as a cleaner alternative to `git checkout -b`.",
    "💡 **Git Tip:** Run `git pull --rebase` to keep your commit history linear.",
    "💡 **Git Tip:** Use `git stash -u` to temporarily save both tracked and untracked files.",
    "🐍 **Python Tip:** Use `zip()` to iterate over multiple lists in parallel cleanly.",
    "🐍 **Python Tip:** Use `collections.Counter` to count item frequencies in one line.",
    "🐍 **Python Tip:** Use f-strings with `=` like `print(f'{var=}')` for instant debugging.",
    '💬 *"First, solve the problem. Then, write the code."* — John Johnson',
    '💬 *"Clean code always looks like it was written by someone who cares."* — Robert C. Martin',
    '💬 *"Talk is cheap. Show me the code."* — Linus Torvalds',
    '💬 *"Make it work, make it right, make it fast."* — Kent Beck',
]

emoji = random.choice(emojis_por_periodo[periodo])
usar_pt = random.choice([True, False])

if usar_pt:
    saudacao = random.choice(saudacoes_pt[periodo])
    frase = (
        f"{emoji} {saudacao} "
        f"{random.choice(incentivos_pt)} "
        f"{random.choice(complementos_pt)}"
    )
    destaque_rodada = random.choice(dicas_pt)
else:
    saudacao = random.choice(saudacoes_en[periodo])
    frase = (
        f"{emoji} {saudacao} "
        f"{random.choice(incentivos_en)} "
        f"{random.choice(complementos_en)}"
    )
    destaque_rodada = random.choice(dicas_en)

nova_linha = f"- **{data_formatada}** — {frase}\n"

linhas_existentes = []
contadores = {
    "madrugada": 0,
    "manha": 0,
    "tarde": 0,
    "noite": 0,
}
total_execucoes = 0
conteudo = ""

try:
    with open("README.md", "r", encoding="utf-8") as arquivo:
        conteudo = arquivo.read()

    linhas_existentes = [
        linha + "\n"
        for linha in conteudo.splitlines()
        if linha.startswith("- **")
    ]

    match_dados = re.search(
        r"STATS:(\d+),(\d+),(\d+),(\d+)",
        conteudo,
    )

    if match_dados:
        contadores["madrugada"] = int(match_dados.group(1))
        contadores["manha"] = int(match_dados.group(2))
        contadores["tarde"] = int(match_dados.group(3))
        contadores["noite"] = int(match_dados.group(4))
    else:
        for linha in linhas_existentes:
            hora_match = re.search(r"às\s*(\d{2}):", linha)
            if not hora_match:
                continue

            hora = int(hora_match.group(1))

            if 0 <= hora < 6:
                contadores["madrugada"] += 1
            elif 6 <= hora < 12:
                contadores["manha"] += 1
            elif 12 <= hora < 18:
                contadores["tarde"] += 1
            else:
                contadores["noite"] += 1

    busca_total = re.search(
        r"Total de check-ins:\s*\*\*(\d+)\*\*",
        conteudo,
    )

    if busca_total:
        total_execucoes = int(busca_total.group(1))
    else:
        total_execucoes = sum(contadores.values())

except FileNotFoundError:
    pass

contadores[periodo] += 1
total_execucoes = sum(contadores.values())
base_percentual = total_execucoes or 1


def gerar_svg_lunar(dados, total, total_geral, ultima_data):
    turnos = [
        ("Madrugada", "00h – 05h", dados["madrugada"], "gradMadrugada"),
        ("Manhã", "06h – 11h", dados["manha"], "gradManha"),
        ("Tarde", "12h – 17h", dados["tarde"], "gradTarde"),
        ("Noite", "18h – 23h", dados["noite"], "gradNoite"),
    ]

    elementos = []
    y_atual = 132

    for nome, horario, quantidade, grad_id in turnos:
        percentual = round((quantidade / total) * 100) if total else 0
        largura = round((quantidade / total) * 570) if total and quantidade else 0

        elementos.append(
            f'<g transform="translate(48,{y_atual})">'
            f'<text x="0" y="0" fill="#ffffff" font-size="15" '
            f'font-weight="600" font-family="Poppins, Arial, sans-serif">{nome}</text>'
            f'<text x="0" y="19" fill="#a1a1aa" font-size="11" '
            f'font-family="Poppins, Arial, sans-serif">{horario}</text>'
            f'<text x="570" y="4" fill="#d8b4fe" font-size="13" '
            f'font-weight="600" text-anchor="end" '
            f'font-family="Poppins, Arial, sans-serif">{quantidade} · {percentual}%</text>'
            f'<rect x="0" y="31" width="570" height="9" rx="5" fill="#24213a"/>'
            f'<rect x="0" y="31" width="{largura}" height="9" rx="5" '
            f'fill="url(#{grad_id})"/>'
            f'</g>'
        )
        y_atual += 61

    ultima_data_svg = escape(ultima_data)

    svg_linhas = [
        '<svg width="720" height="430" viewBox="0 0 720 430" '
        'fill="none" xmlns="http://www.w3.org/2000/svg">',
        '<defs>',
        '<linearGradient id="card" x1="0" y1="0" x2="720" y2="430" gradientUnits="userSpaceOnUse">',
        '<stop offset="0" stop-color="#141427"/>',
        '<stop offset="1" stop-color="#0b0b15"/>',
        '</linearGradient>',
        '<linearGradient id="outline" x1="0" y1="0" x2="720" y2="430" gradientUnits="userSpaceOnUse">',
        '<stop offset="0" stop-color="#a855f7" stop-opacity=".75"/>',
        '<stop offset=".55" stop-color="#7c3aed" stop-opacity=".22"/>',
        '<stop offset="1" stop-color="#6500bb" stop-opacity=".65"/>',
        '</linearGradient>',
        '<linearGradient id="purple" x1="0" y1="0" x2="570" y2="0" gradientUnits="userSpaceOnUse">',
        '<stop stop-color="#6500bb"/><stop offset="1" stop-color="#a855f7"/>',
        '</linearGradient>',
        '<linearGradient id="gradMadrugada" x1="0" y1="0" x2="570" y2="0" gradientUnits="userSpaceOnUse">',
        '<stop stop-color="#6d28d9"/><stop offset="1" stop-color="#c084fc"/>',
        '</linearGradient>',
        '<linearGradient id="gradManha" x1="0" y1="0" x2="570" y2="0" gradientUnits="userSpaceOnUse">',
        '<stop stop-color="#8b5cf6"/><stop offset="1" stop-color="#d8b4fe"/>',
        '</linearGradient>',
        '<linearGradient id="gradTarde" x1="0" y1="0" x2="570" y2="0" gradientUnits="userSpaceOnUse">',
        '<stop stop-color="#6500bb"/><stop offset="1" stop-color="#a78bfa"/>',
        '</linearGradient>',
        '<linearGradient id="gradNoite" x1="0" y1="0" x2="570" y2="0" gradientUnits="userSpaceOnUse">',
        '<stop stop-color="#4c1d95"/><stop offset="1" stop-color="#a855f7"/>',
        '</linearGradient>',
        '<radialGradient id="ambient" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(620 40) rotate(135) scale(270)">',
        '<stop stop-color="#7c3aed" stop-opacity=".22"/><stop offset="1" stop-color="#7c3aed" stop-opacity="0"/>',
        '</radialGradient>',
        '</defs>',
        '<rect x="1" y="1" width="718" height="428" rx="22" fill="url(#card)" stroke="url(#outline)" stroke-width="1.5"/>',
        '<rect x="1" y="1" width="718" height="428" rx="22" fill="url(#ambient)"/>',
        # Pequenos pontos de luz decorativos, inspirados no fundo do site.
        '<circle cx="655" cy="91" r="2" fill="#c084fc" opacity=".7"/>',
        '<circle cx="681" cy="119" r="1.5" fill="#a78bfa" opacity=".6"/>',
        '<circle cx="622" cy="70" r="1.5" fill="#ffffff" opacity=".45"/>',
        '<circle cx="590" cy="104" r="1" fill="#c084fc" opacity=".65"/>',
        '<circle cx="694" cy="66" r="1" fill="#ffffff" opacity=".5"/>',
        '<rect x="34" y="28" width="42" height="42" rx="14" fill="#7c3aed" fill-opacity=".18" stroke="#a855f7" stroke-opacity=".35"/>',
        '<text x="55" y="56" text-anchor="middle" font-size="22" fill="#d8b4fe">☾</text>',
        '<text x="91" y="45" fill="#ffffff" font-size="21" font-weight="600" font-family="Poppins, Arial, sans-serif">Lunar Activity</text>',
        '<text x="91" y="65" fill="#c4b5fd" font-size="12" font-family="Poppins, Arial, sans-serif">Seu ritmo através do universo</text>',
        '<rect x="570" y="36" width="112" height="28" rx="14" fill="#7c3aed" fill-opacity=".15" stroke="#a855f7" stroke-opacity=".35"/>',
        '<circle cx="588" cy="50" r="4" fill="#a78bfa"/>',
        '<text x="601" y="54" fill="#d8b4fe" font-size="10" font-weight="600" letter-spacing=".8" font-family="Poppins, Arial, sans-serif">REGISTRO</text>',
        '<line x1="34" y1="88" x2="686" y2="88" stroke="#ffffff" stroke-opacity=".07"/>',
        '<text x="48" y="112" fill="#a1a1aa" font-size="11" letter-spacing="1.1" font-family="Poppins, Arial, sans-serif">ATIVIDADE POR PERÍODO</text>',
        *elementos,
        '<line x1="34" y1="378" x2="686" y2="378" stroke="#ffffff" stroke-opacity=".08"/>',
        '<text x="48" y="403" fill="#a1a1aa" font-size="11" font-family="Poppins, Arial, sans-serif">LUNAR UNIVERSE</text>',
        f'<text x="672" y="403" fill="#a78bfa" font-size="11" text-anchor="end" font-family="Poppins, Arial, sans-serif">Último pulso: {ultima_data_svg}</text>',
        '</svg>',
    ]

    with open("atividade.svg", "w", encoding="utf-8") as svg_file:
        svg_file.write("\n".join(svg_linhas))


gerar_svg_lunar(
    contadores,
    base_percentual,
    total_execucoes,
    data_formatada,
)

linhas_atualizadas = ([nova_linha] + linhas_existentes)[:10]

dados_ocultos = (
    f"<!-- STATS:{contadores['madrugada']},"
    f"{contadores['manha']},{contadores['tarde']},"
    f"{contadores['noite']} -->"
)

badge_status = (
    "![Status](https://img.shields.io/badge/STATUS-ONLINE-7c3aed"
    "?style=for-the-badge&labelColor=141427)"
)
badge_total = (
    f"![Check-ins](https://img.shields.io/badge/CHECK--INS-"
    f"{total_execucoes}-a855f7?style=for-the-badge&labelColor=141427)"
)
badge_ciclo = (
    f"![Período](https://img.shields.io/badge/PER%C3%8DODO-"
    f"{periodo.upper()}-6500bb?style=for-the-badge&labelColor=141427)"
)
imagem_card = "![Lunar Activity](./atividade.svg)"

cabecalho = (
    "# <div align=\"center\">☾ Lunar Universe</div>\n\n"
    "<div align=\"center\">\n"
    "  <i>Um pequeno registro da jornada, um commit de cada vez.</i>\n"
    "</div>\n\n"
    f"{dados_ocultos}\n"
    "<div align=\"center\">\n"
    f"  {badge_status} {badge_total} {badge_ciclo}\n"
    "</div>\n\n"
    "<div align=\"center\">\n"
    f"  **{total_execucoes}** registros • Atualizado em **{data_formatada}**\n"
    "</div>\n\n"
    f"{imagem_card}\n\n"
    "## ✦ Mensagem do momento\n\n"
    f"> {destaque_rodada}\n\n"
    "## ☾ Últimos registros\n\n"
    "<div align=\"center\">\n\n"
    "</div>\n\n"
)

with open("README.md", "w", encoding="utf-8") as arquivo:
    arquivo.write(cabecalho + "".join(linhas_atualizadas))

print("Check-in atualizado com sucesso!")
print(f"Período: {periodo} | Total de check-ins: {total_execucoes}")
