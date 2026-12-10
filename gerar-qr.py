# Gera assets/qr.svg com o link do botão "Assine agora".
# Uso: python3 gerar-qr.py "https://ingressosujump.com.br/a/SEU_CODIGO"   (requer: pip install qrcode)
import sys, qrcode
url = sys.argv[1] if len(sys.argv) > 1 else "https://ingressosujump.com.br/comprar/uberaba?aba=club-ujump"
q = qrcode.QRCode(border=2, error_correction=qrcode.constants.ERROR_CORRECT_M)
q.add_data(url); q.make(fit=True)
m = q.get_matrix(); n = len(m)
rects = "".join(f'<rect x="{x}" y="{y}" width="1.02" height="1.02"/>' for y, row in enumerate(m) for x, v in enumerate(row) if v)
svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n} {n}" shape-rendering="crispEdges"><rect width="{n}" height="{n}" fill="#fff"/><g fill="#0a0420">{rects}</g></svg>'
open("assets/qr.svg", "w").write(svg)
print("QR gerado para:", url, f"({n}x{n})")
