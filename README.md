# Clube Ujump – Plano Anual · Apresentação

Apresentação animada (HTML único, sem build) do **Clube Ujump – Plano Anual** do Ujump Park (Uberaba-MG).

**Abrir:** https://adilsonzetta.github.io/clube-ujump-apresentacao/

## Como apresentar
- **Setas ← →**, espaço, clique (direita avança / esquerda volta) ou **deslize** no celular
- **F** ou o botão ⛶ para tela cheia (TV / projetor)
- Teclas **1–8** pulam direto para um slide; `#6` no fim do link abre o slide 6

## Trocar o link do botão "Assine agora"
1. Em `index.html`, altere a constante `CTA_URL`.
2. Gere o QR Code novo: `python3 gerar-qr.py "<novo link>"` (requer `pip install qrcode`).

## Link pessoal (`?c=`)
Cada prospect pode abrir a apresentação com um token de convite na query, por exemplo `?c=Ab3_xY9k`. O token precisa casar com `/^[A-Za-z0-9_-]{6,32}$/`.

- Com `c` válido, o botão e o QR do último slide apontam para `https://ingressosujump.com.br/c/<token>`. O QR é gerado no navegador (mesma ideia do `gerar-qr.py`: SVG com correção M e borda 2).
- Ao carregar, a página faz um POST em `https://ingressosujump.com.br/api/public/invite-open?c=<token>` uma vez. Se a resposta for `{valid:true, expires_at}`, os slides de preço e "Assine agora" mostram "Oferta 1º mês grátis válida até HH:MM" no horário local. Se `{valid:false}`, mostram "Este convite expirou" e o botão continua em `/c/<token>`.
- Sem `c`, ou com token inválido, o link e o QR estático seguem `CTA_URL`. Falha de rede ou CORS não mostra selo; o botão continua funcionando.
