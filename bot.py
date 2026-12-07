import random
from datetime import datetime, timezone, timedelta

fuso_brasilia = timezone(timedelta(hours=-3))
agora = datetime.now(fuso_brasilia)
data_formatada = agora.strftime("%d/%m/%Y às %H:%M:%S")

mensagens = [
    "☀️ Good morning, sunshine! Mais um dia para codar.",
    "🌞 Bom dia! Que o café esteja forte e o código sem bugs.",
    "✨ Good morning! Pequenos commits todos os dias.",
    "🚀 Bom dia, sunshine! Foco e consistência.",
    "🌻 Good morning! Novo dia, novas ideias."
]

frase = random.choice(mensagens)
linha = f"- **{data_formatada}** — {frase}\n"

with open("README.md", "a", encoding="utf-8") as arquivo:
    arquivo.write(linha)
