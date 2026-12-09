#!/usr/bin/env python3
"""Genera las hojas carta (HTML) de una propuesta "Sistema por fases" con el diseño AdSync.

Uso: python3 -I render_hojas.py <carpeta-con-contenido_sistema.py> <salida.html>
Lee contenido_sistema.cargar() (mismo modelo de bloques que el motor de Form & Function).
"""
import html
import importlib.util
import pathlib
import re
import sys

src = pathlib.Path(sys.argv[1]).resolve()
out = pathlib.Path(sys.argv[2])
spec = importlib.util.spec_from_file_location("contenido_sistema", src / "contenido_sistema.py")
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)
UI, PAGINAS = C.cargar("es")

FASE_COLOR = {0: "#F59E0B", 1: "#00C6FF", 2: "#F59E0B", 3: "#10B981", 4: "#A78BFA", 5: "#F472B6"}
ICON = {
    "monitor": "🖥️", "user": "👤", "users": "👥", "hardhat": "👷", "house": "🏠", "badge": "🪪",
    "phone-in": "📲", "phone": "📞", "mic": "🎙️", "bot": "🤖", "doc": "📄", "tag": "🏷️", "moon": "🌙",
    "swap": "🔁", "antenna": "📡", "calendar-check": "📅", "calendar": "🗓️", "calendar-plus": "📅",
    "clock": "⏰", "x": "✖️", "bell": "🔔", "message": "💬", "mail": "✉️", "check": "✅", "map-pin": "📍",
    "sync": "🔄", "map": "🗺️", "wave": "👋", "pause": "⏸️", "star": "⭐", "heart": "❤️", "wrench": "🧽",
    "chart": "📊", "clipboard": "📋", "camera": "📸", "notebook": "📓", "link": "🔗", "eye": "👁️",
    "globe": "🌐", "pen": "✍️", "file-plus": "🧾", "folder": "🗂️", "cloud": "☁️", "package": "📦",
    "stamp": "🏛️", "shield": "🛡️", "repeat": "🔄", "handshake": "🤝", "rain": "🌧️",
}


def e(s):
    return html.escape(str(s), quote=True)


def md(s):
    """Texto con **negritas** y {precio:clave}."""
    s = re.sub(r"\{precio:(\w+)\}", lambda m: C.precio(m.group(1)), str(s))
    s = e(s)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)


def ic(name, cls="ic"):
    return f'<span class="{cls}">{ICON.get(name, "•")}</span>' if name else ""


def color(f):
    return FASE_COLOR.get(f or 0, "#F59E0B")


def precio_html(clave):
    """Precio impreso, o "$ ____" para llenarlo a mano cuando la fase no lleva precio."""
    v = C.precio(clave)
    return '<span class="pbl">$<i></i></span>' if v == "$" else e(v)


def lines(n, cls="ln"):
    return "".join(f'<div class="{cls}"></div>' for _ in range(n))


# ───────────────────────── bloques
def b_hero(b, p):
    chips = "".join(
        f'<div class="hchip" style="--c:{color(c["fase"])}"><span class="dot"></span>{e(c["texto"])}</div>'
        for c in b.get("chips", []))
    return f'''<div class="hero">
  <div class="ey">{e(b["kicker"])}</div>
  <h1>{e(b["titulo"])}<br><span>{e(b["acento"])}</span></h1>
  <p class="htx">{md(b["texto"])}</p>
  <div class="hchips">{chips}</div>
  <div class="hpara">{md(b["para"])}</div>
</div>'''


def b_encabezado(b, p):
    c = color(p["fase"])
    lead = f'<p class="lead">{md(b["lead"])}</p>' if b.get("lead") else ""
    return f'''<div class="enc"><div class="ey" style="color:{c}">{e(b["kicker"])}</div>
<h2>{e(b["titulo"])} <span style="color:{c}">{e(b["acento"])}</span></h2>{lead}</div>'''


def b_nota(b, p):
    tono = b.get("tono")
    c = {"fase": color(p["fase"]), "resuelve": "#10B981"}.get(tono, "#F59E0B")
    icon = {"fase": "💡", "resuelve": "🎯"}.get(tono, "⚠️")
    return f'<div class="no" style="border-color:{c}"><span class="ni">{icon}</span><p>{md(b["texto"])}</p></div>'


def b_stats(b, p):
    its = "".join(f'<div class="stat"><b>{e(a)}</b><span>{md(t)}</span></div>' for a, t in b["items"])
    fuente = f'<div class="fuente">{e(b["fuente"])}</div>' if b.get("fuente") else ""
    return f'<div class="stats">{its}</div>{fuente}'


def b_tablero(b, p):
    gs = []
    for g in b["grupos"]:
        k = "".join(f'<div><b>{e(v)}</b><span>{e(lbl)}</span></div>' for lbl, v in g["items"])
        gs.append(f'<div class="tg" style="--c:{color(g["fase"])}"><h5>{e(g["titulo"])}<small>{e(UI["fase_corto"][g["fase"]])}</small></h5><div class="tk">{k}</div></div>')
    pie = f'<div class="mpie">{md(b["pie"])}</div>' if b.get("pie") else ""
    return f'''<div class="maq"><div class="mtop"><span class="mdots"><i></i><i></i><i></i></span><span class="mtit">{e(b["titulo"])}</span>
<span class="mej">{e(UI["ejemplo"])}</span></div><div class="tgr">{"".join(gs)}</div>{pie}</div>'''


def b_problemas(b, p):
    its = "".join(f'''<div class="prob"><div class="pn">{e(i["n"])}</div><div><h4>{e(i["titulo"])}</h4>
<p>{md(i["texto"])}</p></div></div>''' for i in b["items"])
    fuente = f'<div class="fuente">{e(b["fuente"])}</div>' if b.get("fuente") else ""
    return f'<div class="probs">{its}</div>{fuente}'


def b_roles(b, p):
    def card(r):
        sub = f'<span class="rsub">{e(r["sub"])}</span>' if r.get("sub") else ""
        return f'''<div class="role">{ic(r["icono"], "ric")}<div><h4>{e(r["titulo"])} {sub}</h4>
<p>{md(r["texto"])}</p></div></div>'''
    rs = b["roles"]
    half = (len(rs) + 1) // 2
    top = "".join(card(r) for r in rs[:half])
    bot = "".join(card(r) for r in rs[half:])
    ce = b["centro"]
    return f'''<div class="roles">
<div class="rgrid">{top}</div>
<div class="rcentro">{ic(ce["icono"], "ric")}<div><h4>{e(ce["titulo"])}</h4><p>{md(ce["texto"])}</p></div></div>
<div class="rgrid">{bot}</div></div>'''


def b_recorrido(b, p):
    pasos = []
    for i, s in enumerate(b["pasos"]):
        pasos.append(f'<div class="paso" style="--c:{color(s["fase"])}"><span class="pnum">{i + 1}</span>{e(s["texto"])}</div>')
    leyenda = "".join(
        f'<span class="ley" style="--c:{color(f)}"><span class="dot"></span>{e(UI["fase_corto"][f])}</span>' for f in sorted(UI["fase_corto"])
        if any(s["fase"] == f for s in b["pasos"]))
    return f'''<div class="reco"><div class="btit">{e(b["titulo"])}</div>
<div class="pasos">{'<span class="flecha">→</span>'.join(pasos)}</div><div class="leyenda">{leyenda}</div></div>'''


def b_flujo(b, p):
    c = color(p["fase"])
    rows = []
    for n, i in enumerate(b["items"], 1):
        body = f'<div class="fbody">{ic(i["icono"], "fic")}<div><h4>{e(i["titulo"])}</h4><p>{md(i["texto"])}</p></div></div>'
        if i.get("alt"):
            a = i["alt"]
            body = (f'<div class="fbody fsplit"><div class="fhalf">{ic(i["icono"], "fic")}<div><h4>{e(i["titulo"])}</h4><p>{md(i["texto"])}</p></div></div>'
                    f'<div class="obien">{e(UI["o_bien"])}</div>'
                    f'<div class="fhalf">{ic(a["icono"], "fic")}<div><h4>{e(a["titulo"])}</h4><p>{md(a["texto"])}</p></div></div></div>')
        rows.append(f'<div class="frow"><div class="fn" style="background:{c}">{n}</div>{body}</div>')
    pie = f'<div class="fpie">{md(b["pie"])}</div>' if b.get("pie") else ""
    return f'<div class="flujo"><div class="btit">{e(b["titulo"])}</div>{"".join(rows)}{pie}</div>'


def b_tarjetas(b, p):
    its = "".join(f'<div class="tar">{ic(i["icono"], "tic")}<h4>{e(i["titulo"])}</h4><p>{md(i["texto"])}</p></div>' for i in b["items"])
    fuente = f'<div class="fuente">{e(b["fuente"])}</div>' if b.get("fuente") else ""
    return f'<div class="tars" style="grid-template-columns:repeat({b.get("cols", 3)},1fr)">{its}</div>{fuente}'


def b_ramas(b, p):
    o = b["origen"]
    cols = []
    tone = {"agendo": "#10B981", "cotizo": "#F59E0B", "seguimiento": "#00C6FF", "no": "#94A3B8"}
    for op in b["opciones"]:
        c = tone.get(op.get("clave"), "#00C6FF")
        lis = "".join(f"<li>{md(d)}</li>" for d in op["dispara"])
        cols.append(f'''<div class="rama" style="--c:{c}"><div class="rtag">{ic(op["icono"], "")} {e(op["etiqueta"])}</div>
<div class="rdisp">{e(UI["dispara"])}</div><ul>{lis}</ul></div>''')
    return f'''<div class="ramas"><div class="rorigen">{ic(o["icono"], "fic")}<div><h4>{e(o["titulo"])}</h4><p>{md(o["texto"])}</p></div></div>
<div class="rcols">{"".join(cols)}</div></div>'''


def b_maqueta(b, p):
    head = "".join(f"<th>{e(c)}</th>" for c in b["columnas"])
    rows = []
    for f in b["filas"]:
        tds = []
        for j, v in enumerate(f):
            if j == b.get("estado_col"):
                k = "ok" if ("✓" in v or "AGEND" in v) else ("warn" if ("⏳" in v or "SEGUIM" in v) else "info")
                tds.append(f'<td><span class="est {k}">{e(v)}</span></td>')
            else:
                tds.append(f"<td>{e(v)}</td>")
        rows.append("<tr>" + "".join(tds) + "</tr>")
    if b.get("total"):
        rows.append('<tr class="tot">' + "".join(f"<td>{e(v)}</td>" for v in b["total"]) + "</tr>")
    pie = f'<div class="mpie">{md(b["pie"])}</div>' if b.get("pie") else ""
    return f'''<div class="maq"><div class="mtop"><span class="mdots"><i></i><i></i><i></i></span><span class="mtit">{e(b["titulo"])}</span>
<span class="mej">{e(UI["ejemplo"])}</span></div><table><thead><tr>{head}</tr></thead><tbody>{"".join(rows)}</tbody></table>{pie}</div>'''


def b_cierre(b, p):
    c = color(b["fase"])
    lis = "".join(f"<li>{md(i)}</li>" for i in b["incluye"])
    return f'''<div class="cierre"><div class="cinc"><div class="btit">{e(UI["incluye"])}</div><ul>{lis}</ul></div>
<div class="cprecio" style="--c:{c}"><div class="cpl">{e(UI["inversion_fase"])}</div>
<div class="cpp">{precio_html(b["precio_clave"])}</div><div class="cps">{e(UI["pago_unico"])} · {e(b["pagos"])}</div>
<div class="cpt"><b>{e(UI["tiempo"])}:</b> {md(b["tiempo"])}</div>
<div class="cdec"><span class="box"></span>{e(UI["si"])}<span class="box"></span>{e(UI["no"])}</div></div></div>'''


def b_notas(b, p):
    n = b.get("lineas", 4)
    return f'''<div class="notas"><div class="btit">{e(UI["notas_titulo"])}</div><div class="ncols">
<div class="ncol"><div class="nq"><span class="sg">+</span>{e(b["agregar"])}</div><div class="rule" style="min-height:{n*24}px"></div></div>
<div class="ncol"><div class="nq"><span class="sg">−</span>{e(b["quitar"])}</div><div class="rule" style="min-height:{n*24}px"></div></div></div></div>'''


def b_inversion(b, p):
    filas = "".join(f'''<div class="ifila" style="--c:{color(f["fase"])}"><div class="ibar"></div><div class="itx"><h4>{e(f["titulo"])}</h4>
<p>{md(f["desc"])}</p></div><div class="ipr">{precio_html(f["precio_clave"])}<small>{e(UI["pago_unico"])}</small></div></div>''' for f in b["filas"])
    mens = "".join(f'''<div class="imes"><div class="itx"><h4>{e(m["titulo"])}</h4><p>{md(m["desc"])}</p></div>
<div class="ipr m">{precio_html(m["precio_clave"])}<small>{e(UI["por_mes"])}</small></div></div>''' for m in b.get("mensual", []))
    notas = "".join(f"<li>{md(n)}</li>" for n in b.get("notas", []))
    una = len(b.get("mensual", [])) == 1
    mtit = "Mensualidad del sistema" if una else "Mensualidad · elija una"
    return f'''<div class="inv"><div class="btit">Por fase · pago único</div>{filas}
<div class="btit" style="margin-top:10px">{mtit}</div><div class="imeses{' uno' if una else ''}">{mens}</div>
<ul class="inotas">{notas}</ul></div>'''


def b_mejoras(b, p):
    its = "".join(f'<div class="tar">{ic(i["icono"], "tic")}<h4>{e(i["titulo"])}</h4><p>{md(i["texto"])}</p></div>' for i in b["ideas"])
    return f'''<div class="tars" style="grid-template-columns:repeat(2,1fr)">{its}</div>
<div class="libre"><div class="nq"><span class="sg">+</span>Sus ideas</div><div class="rule" style="min-height:{b.get("lineas", 6)*24}px"></div></div>'''


def b_contacto(b, p):
    return f'''<div class="ctaf"><div><h2>{e(b["titulo"])}</h2><p>{e(b["sub"])}</p></div>
<div class="ctacts"><div class="cc"><div class="cci">👤</div><span>{e(b["nombre"])}</span></div>
<div class="cc"><div class="cci">📞</div><span>{e(b["tel"])}</span></div>
<div class="cc"><div class="cci">✉</div><span>{e(b["correo"])}</span></div></div></div>'''


def b_preguntas(b, p):
    out = []
    for g in b["grupos"]:
        f = g.get("fase", 0)
        c = color(f) if f else "#E2E8F0"
        tit = g.get("titulo") or UI["fase_nombre"][f]
        icon = ic(g["icono"], "") + " " if g.get("icono") else ""
        dec = ""
        if g.get("decide"):
            ops = "".join(f'<span class="box"></span>{e(o)}' for o in b["opciones"])
            dec = f'<div class="pdec">{e(b["decide"])} {ops}</div>'
        qs = "".join(f'<div class="pq"><span>{e(q)}</span><div class="ln"></div></div>' for q in g["preguntas"])
        out.append(f'<div class="pgr" style="--c:{c}"><div class="pgh"><span class="pgt">{icon}{e(tit)}</span>{dec}</div>{qs}</div>')
    return "".join(out)


def b_libreta(b, p):
    cols = []
    for c in b["columnas"]:
        sg = e(c["signo"]) if c.get("signo") else ICON.get(c.get("icono"), "")
        cols.append(f'<div class="lcol"><div class="nq"><span class="sg">{sg}</span>{e(c["titulo"])}</div><div class="rule"></div></div>')
    pie = f'<div class="fpie">{md(b["pie"])}</div>' if b.get("pie") else ""
    return f'<div class="libreta">{"".join(cols)}</div>{pie}'


def b_valor(b, p):
    head = "".join(f"<th>{e(c)}</th>" for c in b["columnas"])
    rows = []
    for i, f in enumerate(b["filas"]):
        res = " res" if len(f) > 3 and f[3] == "resultado" else ""
        rows.append(f'<tr class="vrow{res}"><td>{e(f[0])}</td><td class="vej">{e(f[1])}</td><td class="vsu">{e(f[2])}</td></tr>')
    pie = f'<div class="vpie">{md(b["pie"])}</div>' if b.get("pie") else ""
    return f'''<div class="valor"><div class="btit">{e(b["titulo"])}</div><table><thead><tr>{head}</tr></thead>
<tbody>{"".join(rows)}</tbody></table>{pie}</div>'''


def b_resuelve(b, p):
    rows = []
    for f in b["filas"]:
        c = color(f["fase"])
        rows.append(f'''<div class="rsv" style="--c:{c}"><div class="rsf">{e(UI["fase_corto"][f["fase"]])}</div>
<div class="rsc cp"><span class="rsl">El problema</span><p>{md(f["problema"])}</p></div><div class="rsa">→</div>
<div class="rsc cs"><span class="rsl">Cómo se resuelve</span><p>{md(f["solucion"])}</p></div><div class="rsa">→</div>
<div class="rsc cr"><span class="rsl">Lo que usted ve</span><p>{md(f["resultado"])}</p></div></div>''')
    return f'<div class="rsvs">{"".join(rows)}</div>'


def b_gana(b, p):
    lis = "".join(f"<li>{md(i)}</li>" for i in b["items"])
    return f'<div class="gana"><div class="gtit">Lo que usted gana</div><ul>{lis}</ul></div>'


def b_esquema(b, p):
    def item(i):
        return (f'<div class="esi" style="--c:{color(i["fase"])}">{ic(i["icono"], "esic")}'
                f'<div><h4>{e(i["titulo"])}</h4><p>{md(i["texto"])}</p></div></div>')
    ent = "".join(item(i) for i in b["entradas"])
    sal = "".join(item(i) for i in b["salidas"])
    c = b["centro"]
    lis = "".join(f"<li>{md(x)}</li>" for x in c["items"])
    pie = f'<div class="fpie">{md(b["pie"])}</div>' if b.get("pie") else ""
    return f'''<div class="esq">
<div class="escol"><div class="btit">{e(b["entradas_titulo"])}</div>{ent}</div>
<div class="esar">→</div>
<div class="escen" style="--c:{color(c["fase"])}">{ic(c["icono"], "esbig")}<h3>{e(c["titulo"])}</h3><ul>{lis}</ul></div>
<div class="esar">→</div>
<div class="escol"><div class="btit">{e(b["salidas_titulo"])}</div>{sal}</div>
</div>{pie}'''


BLOQUES = {k[2:]: v for k, v in globals().items() if k.startswith("b_")}


def pagina(p, n, total):
    f = p["fase"]
    body = "".join(BLOQUES[b["t"]](b, p) for b in p["bloques"])
    fase_chip = ""
    if f:
        fase_chip = f'<span class="fchip" style="--c:{color(f)}">{e(UI["fase_nombre"][f])}</span>'
    cls = "page cover" if p["id"] == "portada" else "page"
    return f'''<div class="{cls}" id="{e(p["id"])}">
<div class="ph"><div class="adlogo">AdSync<span>AI Agency</span></div><div class="phr">{fase_chip}<span class="ph-badge">{e(UI["badge"])}</span></div></div>
<div class="pb"><div class="pbi">{body}</div></div>
<div class="pf"><span>{e(UI["pie_izq"])}</span><span>{e(UI["pag"])} {n} / {total} · {e(UI["pie_der"])}</span></div>
</div>'''


CSS = (pathlib.Path(__file__).resolve().parent / "hojas.css").read_text(encoding="utf-8")
pages = "\n".join(pagina(p, i + 1, len(PAGINAS)) for i, p in enumerate(PAGINAS))
doc = f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(UI["titulo_doc"])}</title><style>{CSS}</style></head>
<body>
{pages}
<script>
// Agranda un poco las hojas que quedan con espacio libre (sin pasarse de la hoja).
function fit(){{
  document.querySelectorAll('.page:not(.cover):not(#inversion)').forEach(function(p){{
    var pbi=p.querySelector('.pbi');
    if(pbi.querySelector('.rule,.pgr')) return;
    var z=parseFloat(getComputedStyle(pbi).zoom)||1;
    while(pbi.scrollHeight>pbi.clientHeight+1 && z>1.0){{ z-=0.02; pbi.style.zoom=z.toFixed(2); }}
    while(z<1.56){{
      pbi.style.zoom=(z+0.02).toFixed(2);
      if(pbi.scrollHeight>pbi.clientHeight+1){{pbi.style.zoom=z.toFixed(2);break;}}
      z+=0.02;
    }}
  }});
  window.__fitted=true;
}}
document.fonts.ready.then(fit);
</script>
</body></html>'''
out.write_text(doc, encoding="utf-8")
print("ok", out, len(PAGINAS), "hojas")
