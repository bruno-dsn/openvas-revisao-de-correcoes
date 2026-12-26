"""Relatório offline. O HTML contém apenas a tabela e os textos locais."""
from html import escape
from pathlib import Path

def mostrar(numero, titulo, area, indicadores, colunas, linhas, pergunta, resposta):
    def h(x):
        return escape(str(x))

    cards = ''.join(f'<div><small>{h(k)}</small><b>{h(v)}</b></div>' for k,v in indicadores)
    header = ''.join(f'<th>{h(c)}</th>' for c in colunas)
    body = ''
    print(titulo)
    print(' | '.join(colunas))
    for row in linhas:
        print(' | '.join(map(str, row)))
        body += '<tr>' + ''.join(f'<td>{h(c)}</td>' for c in row) + '</tr>'
    pagina = """<!doctype html><html lang="pt-BR"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>
*{box-sizing:border-box}
body{margin:0;background:#f4f5f7;color:#171a20;font:17px/1.46 Arial,Helvetica,sans-serif}
main{max-width:1180px;margin:auto;background:white;min-height:620px;padding:0 52px 24px}
header{background:url(data:image/svg+xml;base64,PHN2ZyB2aWV3Qm94PSIwIDAgNDYwIDI3MCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48ZGVmcz48bGluZWFyR3JhZGllbnQgaWQ9ImciIHgyPSIwLjgiIHkyPSIxIj48c3RvcCBzdG9wLWNvbG9yPSIjZDVlNmZmIi8+PHN0b3Agb2Zmc2V0PSIuMzUiIHN0b3AtY29sb3I9IiM3NmJhZmYiLz48c3RvcCBvZmZzZXQ9Ii43IiBzdG9wLWNvbG9yPSIjNDc3OWZmIi8+PHN0b3Agb2Zmc2V0PSIxIiBzdG9wLWNvbG9yPSIjZDJmNGZmIi8+PC9saW5lYXJHcmFkaWVudD48L2RlZnM+PGcgZmlsbD0ibm9uZSIgc3Ryb2tlPSJ1cmwoI2cpIiBzdHJva2Utd2lkdGg9IjEuMTUiPjxlbGxpcHNlIHJ4PSIxMzAuOSIgcnk9IjQ0LjAiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDIzMy4wIDExMC4wKSByb3RhdGUoMTIuMCkiIG9wYWNpdHk9IjAuNTMiLz48ZWxsaXBzZSByeD0iMTMwLjkiIHJ5PSI0NS43IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyMzMuNSAxMTEuNSkgcm90YXRlKDE1LjUpIiBvcGFjaXR5PSIwLjU0Ii8+PGVsbGlwc2Ugcng9IjEzMC45IiByeT0iNDcuNCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjMzLjkgMTEzLjEpIHJvdGF0ZSgxOS4xKSIgb3BhY2l0eT0iMC41NSIvPjxlbGxpcHNlIHJ4PSIxMzAuOSIgcnk9IjQ5LjAiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDIzNC40IDExNC42KSByb3RhdGUoMjIuNikiIG9wYWNpdHk9IjAuNTYiLz48ZWxsaXBzZSByeD0iMTMwLjkiIHJ5PSI1MC43IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyMzQuOSAxMTYuMSkgcm90YXRlKDI2LjEpIiBvcGFjaXR5PSIwLjU3Ii8+PGVsbGlwc2Ugcng9IjEzMC45IiByeT0iNTIuNCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjM1LjQgMTE3LjYpIHJvdGF0ZSgyOS42KSIgb3BhY2l0eT0iMC41OCIvPjxlbGxpcHNlIHJ4PSIxMzAuOSIgcnk9IjU0LjEiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDIzNS44IDExOS4yKSByb3RhdGUoMzMuMikiIG9wYWNpdHk9IjAuNTkiLz48ZWxsaXBzZSByeD0iMTMwLjkiIHJ5PSI1NS43IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyMzYuMyAxMjAuNykgcm90YXRlKDM2LjcpIiBvcGFjaXR5PSIwLjYwIi8+PGVsbGlwc2Ugcng9IjEzMC45IiByeT0iNTcuNCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjM2LjggMTIyLjIpIHJvdGF0ZSg0MC4yKSIgb3BhY2l0eT0iMC42MSIvPjxlbGxpcHNlIHJ4PSIxMzAuOSIgcnk9IjU5LjEiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDIzNy4yIDEyMy44KSByb3RhdGUoNDMuOCkiIG9wYWNpdHk9IjAuNjMiLz48ZWxsaXBzZSByeD0iMTMwLjkiIHJ5PSI2MC44IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyMzcuNyAxMjUuMykgcm90YXRlKDQ3LjMpIiBvcGFjaXR5PSIwLjY0Ii8+PGVsbGlwc2Ugcng9IjEzMC45IiByeT0iNjIuNCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjM4LjIgMTI2LjgpIHJvdGF0ZSg1MC44KSIgb3BhY2l0eT0iMC42NSIvPjxlbGxpcHNlIHJ4PSIxMzAuOSIgcnk9IjY0LjEiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDIzOC42IDEyOC40KSByb3RhdGUoNTQuNCkiIG9wYWNpdHk9IjAuNjYiLz48ZWxsaXBzZSByeD0iMTMwLjkiIHJ5PSI2NS44IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyMzkuMSAxMjkuOSkgcm90YXRlKDU3LjkpIiBvcGFjaXR5PSIwLjY3Ii8+PGVsbGlwc2Ugcng9IjEzMC45IiByeT0iNjcuNSIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjM5LjYgMTMxLjQpIHJvdGF0ZSg2MS40KSIgb3BhY2l0eT0iMC42OCIvPjxlbGxpcHNlIHJ4PSIxMzAuOSIgcnk9IjY5LjEiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI0MC4xIDEzMi45KSByb3RhdGUoNjQuOSkiIG9wYWNpdHk9IjAuNjkiLz48ZWxsaXBzZSByeD0iMTMwLjkiIHJ5PSI3MC44IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyNDAuNSAxMzQuNSkgcm90YXRlKDY4LjUpIiBvcGFjaXR5PSIwLjcwIi8+PGVsbGlwc2Ugcng9IjEzMC45IiByeT0iNzIuNSIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjQxLjAgMTM2LjApIHJvdGF0ZSg3Mi4wKSIgb3BhY2l0eT0iMC43MSIvPjxlbGxpcHNlIHJ4PSIxMzAuOSIgcnk9Ijc0LjIiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI0MS41IDEzNy41KSByb3RhdGUoNzUuNSkiIG9wYWNpdHk9IjAuNzIiLz48ZWxsaXBzZSByeD0iMTMwLjkiIHJ5PSI3NS45IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyNDEuOSAxMzkuMSkgcm90YXRlKDc5LjEpIiBvcGFjaXR5PSIwLjczIi8+PGVsbGlwc2Ugcng9IjEzMC45IiByeT0iNzcuNSIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjQyLjQgMTQwLjYpIHJvdGF0ZSg4Mi42KSIgb3BhY2l0eT0iMC43NCIvPjxlbGxpcHNlIHJ4PSIxMzAuOSIgcnk9Ijc5LjIiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI0Mi45IDE0Mi4xKSByb3RhdGUoODYuMSkiIG9wYWNpdHk9IjAuNzUiLz48ZWxsaXBzZSByeD0iMTMwLjkiIHJ5PSI4MC45IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyNDMuNCAxNDMuNikgcm90YXRlKDg5LjYpIiBvcGFjaXR5PSIwLjc2Ii8+PGVsbGlwc2Ugcng9IjEzMC45IiByeT0iODIuNiIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjQzLjggMTQ1LjIpIHJvdGF0ZSg5My4yKSIgb3BhY2l0eT0iMC43NyIvPjxlbGxpcHNlIHJ4PSIxMzAuOSIgcnk9Ijg0LjIiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI0NC4zIDE0Ni43KSByb3RhdGUoOTYuNykiIG9wYWNpdHk9IjAuNzgiLz48ZWxsaXBzZSByeD0iMTMwLjkiIHJ5PSI4NS45IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyNDQuOCAxNDguMikgcm90YXRlKDEwMC4yKSIgb3BhY2l0eT0iMC43OSIvPjxlbGxpcHNlIHJ4PSIxMzAuOSIgcnk9Ijg3LjYiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI0NS4yIDE0OS44KSByb3RhdGUoMTAzLjgpIiBvcGFjaXR5PSIwLjgxIi8+PGVsbGlwc2Ugcng9IjEzMC45IiByeT0iODkuMyIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjQ1LjcgMTUxLjMpIHJvdGF0ZSgxMDcuMykiIG9wYWNpdHk9IjAuODIiLz48ZWxsaXBzZSByeD0iMTMwLjkiIHJ5PSI5MC45IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyNDYuMiAxNTIuOCkgcm90YXRlKDExMC44KSIgb3BhY2l0eT0iMC44MyIvPjxlbGxpcHNlIHJ4PSIxMzAuOSIgcnk9IjkyLjYiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI0Ni42IDE1NC40KSByb3RhdGUoMTE0LjQpIiBvcGFjaXR5PSIwLjg0Ii8+PGVsbGlwc2Ugcng9IjEzMC45IiByeT0iOTQuMyIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjQ3LjEgMTU1LjkpIHJvdGF0ZSgxMTcuOSkiIG9wYWNpdHk9IjAuODUiLz48ZWxsaXBzZSByeD0iMTMwLjkiIHJ5PSI5Ni4wIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyNDcuNiAxNTcuNCkgcm90YXRlKDEyMS40KSIgb3BhY2l0eT0iMC44NiIvPjxlbGxpcHNlIHJ4PSIxMzAuOSIgcnk9Ijk3LjYiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI0OC4xIDE1OC45KSByb3RhdGUoMTI0LjkpIiBvcGFjaXR5PSIwLjg3Ii8+PGVsbGlwc2Ugcng9IjEzMC45IiByeT0iOTkuMyIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjQ4LjUgMTYwLjUpIHJvdGF0ZSgxMjguNSkiIG9wYWNpdHk9IjAuODgiLz48ZWxsaXBzZSByeD0iMTMwLjkiIHJ5PSIxMDEuMCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjQ5LjAgMTYyLjApIHJvdGF0ZSgxMzIuMCkiIG9wYWNpdHk9IjAuODkiLz48L2c+PC9zdmc+) right -3% center / auto 124% no-repeat,radial-gradient(ellipse at 84% 110%,#204eb8,transparent 47%),linear-gradient(116deg,#101217,#141e30 60%,#112955);color:#fff;margin:0 -52px;padding:30px 52px 36px;min-height:218px}
header div,.barra,.nums,footer{display:flex;align-items:center;justify-content:space-between;gap:12px}
header div{font-size:13px;letter-spacing:.19em;font-weight:bold}
header span:last-child{font-size:12px;letter-spacing:.12em;border-radius:4px;padding:7px 14px;background:#345ee5}
h1{font-size:clamp(32px,4.2vw,49px);letter-spacing:-.046em;max-width:65%;font-weight:600;line-height:1.06;margin:28px 0 0;text-wrap:balance}
.nums{margin:0;padding:23px 0;border-bottom:1px solid #dce0e6}
.nums>div{flex:1;text-align:center;border-left:1px solid #dde1e6}
.nums>div:first-child{border:0}
.nums b{display:block;letter-spacing:-.04em;font-weight:600;font-size:30px;line-height:1.2}
small{color:#535966;font-size:15px;display:block;margin:0 0 3px}
.barra{margin:23px 0 14px}.barra strong{font-size:21px;letter-spacing:-.025em}
input{padding:10px 15px;font:inherit;background:#f4f5f7;max-width:48%;border:1px solid #e3e6eb;border-radius:5px;color:#171a20}
input:focus-visible,summary:focus-visible{outline:3px solid #345ee5}
.roll{overflow:auto}table{border-collapse:collapse;width:100%;white-space:nowrap;text-align:left;font-variant-numeric:tabular-nums}
td,th{padding:13px 16px;border-bottom:1px solid #e3e6ea}
th{background:#f3f5f8;color:#4b5463;font-size:14px;font-weight:600}
td:first-child{font-weight:600}
td:last-child{color:#254fc2;font-weight:600}
tr:hover td{background:#f5f8ff}
details{margin-top:25px;background:#f0f5ff;border-left:4px solid #345ee5;padding:16px 22px;border-radius:4px}
summary{cursor:pointer;font-size:18px;font-weight:600;letter-spacing:-.01em}p{margin:8px 0 0;color:#343d4c}
footer{font-size:14px;color:#606a79;margin-top:20px}
@media(max-width:820px){main{padding:0 18px 18px}header{margin:0 -18px;padding:18px;min-height:185px;background-size:auto 90%,auto,auto;background-position:right -105px bottom,center,center}header div{font-size:11px}h1{font-size:30px;max-width:68%;text-shadow:0 1px 5px #000}.nums b{font-size:20px;overflow-wrap:anywhere}small{font-size:13px}td{font-size:15px}.nums{gap:4px}.nums>div{padding:0 4px}header span:last-child{font-size:10px}}
@media(max-width:520px){header{background-image:linear-gradient(110deg,#0c1422,#224c9c);background-size:cover;background-position:center}h1{max-width:100%}header div{letter-spacing:.06em}.nums b{font-size:18px}.barra strong{font-size:17px}}
</style>"""
    pagina += f"""<title>{h(titulo)}</title><main>
<header><div><span>BRUNO NUNES &nbsp; / &nbsp; LAB 0{numero}</span><span>{h(area)}</span></div>
<h1>{h(titulo)}</h1></header><section class="nums">{cards}</section>
<div class="barra"><strong>Resultados · <span id="total">{len(linhas)}</span></strong>
<input type="search" placeholder="Filtrar linhas" aria-label="Filtrar linhas"></div>
<div class="roll"><table><thead><tr>{header}</tr></thead><tbody>{body}</tbody></table></div>
<details><summary>{h(pergunta)}</summary><p>{h(resposta)}</p></details>
<footer>Estudo independente com dados de laboratório &nbsp; · &nbsp; O filtro altera apenas a tabela.</footer></main>"""
    pagina += """<script>
document.querySelector('input').oninput=e=>{
 let n=0
 document.querySelectorAll('tbody tr').forEach(r=>{
   r.hidden=!r.textContent.toLowerCase().includes(e.target.value.toLowerCase().trim())
   if(!r.hidden)n++
 })
 document.querySelector('#total').textContent=n
}
</script></html>"""
    Path('resultado.html').write_text(pagina,encoding='utf-8')
    print('Abra resultado.html para ver a tabela e responder à pergunta.')
