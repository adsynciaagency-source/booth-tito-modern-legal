#!/usr/bin/env python3
"""Genera la PRESENTACIÓN 16:9 (HTML navegable + base para PDF) de una propuesta "Sistema por fases".

Uso: python3 -I render_presentacion.py <carpeta-con-contenido_sistema.py> <salida.html>
Toma los bloques de contenido_sistema.PAGINAS (los mismos de las hojas) y los reparte en diapositivas,
con el estilo del deck de Form & Function / Universal: crema, portada oscura, una portada de color por fase.
En pantalla: ← → (o clic) para avanzar, F pantalla completa. Al imprimir: una diapositiva por página.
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
P = {p["id"]: p for p in PAGINAS}

CLIENTE_INICIALES = "FA"
PIE = "Full Access 360 Exterior Cleaning — Sistema por fases · Diciembre 2026"
FASE_COLOR = {0: "#C0602E", 1: "#2F7E99", 2: "#B5852F", 3: "#45803F", 4: "#C0602E", 5: "#7B5294"}
FASE_LUZ = {1: "#5BC6E0", 2: "#E7B556", 3: "#86C978", 4: "#EE8A55", 5: "#C59BE3"}
FASE_SOLO = C.FASE_SOLO
FASE_ICONOS = {1: ["calendar", "users", "bell", "map", "rain", "message"],
               2: ["repeat", "user", "bell", "check", "calendar-plus", "chart"],
               3: ["house", "mail", "repeat", "globe", "pen", "chart"],
               4: ["phone-in", "bot", "mic", "doc", "clipboard", "bell"],
               5: ["map-pin", "camera", "file-plus", "star", "shield", "chart"]}

_I = {
    "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/>',
    "mic": '<path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3Z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><path d="M12 19v3"/>',
    "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
    "user": '<path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
    "bot": '<path d="M12 8V4H8"/><rect width="16" height="12" x="4" y="8" rx="2"/><path d="M2 14h2"/><path d="M20 14h2"/><path d="M15 13v2"/><path d="M9 13v2"/>',
    "calendar": '<rect width="18" height="18" x="3" y="4" rx="2"/><path d="M16 2v4"/><path d="M8 2v4"/><path d="M3 10h18"/>',
    "doc": '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M10 9H8"/><path d="M16 13H8"/><path d="M16 17H8"/>',
    "mail": '<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>',
    "message": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
    "bell": '<path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/>',
    "check": '<circle cx="12" cy="12" r="10"/><path d="m9 12 2 2 4-4"/>',
    "map-pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>',
    "map": '<path d="M3 6l6-3 6 3 6-3v15l-6 3-6-3-6 3z"/><path d="M9 3v15"/><path d="M15 6v15"/>',
    "camera": '<path d="M14.5 4h-5L7 7H4a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-3l-2.5-3z"/><circle cx="12" cy="13" r="3"/>',
    "file-plus": '<path d="M4 2v20l2-1 2 1 2-1 2 1 2-1 2 1 2-1 2 1V2l-2 1-2-1-2 1-2-1-2 1-2-1-2 1Z"/><path d="M16 8h-6a2 2 0 1 0 0 4h4a2 2 0 1 1 0 4H8"/><path d="M12 17.5v-11"/>',
    "star": '<path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01z"/>',
    "shield": '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/>',
    "chart": '<path d="M3 3v18h18"/><path d="M18 17V9"/><path d="M13 17V5"/><path d="M8 17v-3"/>',
    "clipboard": '<rect width="8" height="4" x="8" y="2" rx="1"/><path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"/><path d="M12 11h4"/><path d="M12 16h4"/><path d="M8 11h.01"/><path d="M8 16h.01"/>',
    "repeat": '<path d="m17 2 4 4-4 4"/><path d="M3 11v-1a4 4 0 0 1 4-4h14"/><path d="m7 22-4-4 4-4"/><path d="M21 13v1a4 4 0 0 1-4 4H3"/>',
    "house": '<path d="m3 9 9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/>',
    "swap": '<path d="M8 3 4 7l4 4"/><path d="M4 7h16"/><path d="m16 21 4-4-4-4"/><path d="M20 17H4"/>',
    "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
    "x": '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
    "rain": '<path d="M4 14.9A7 7 0 1 1 15.71 8h1.79a4.5 4.5 0 0 1 2.5 8.24"/><path d="M16 14v6"/><path d="M8 14v6"/><path d="M12 16v6"/>',
    "handshake": '<path d="m11 17 2 2a1 1 0 1 0 3-3"/><path d="m14 14 2.5 2.5a1 1 0 1 0 3-3l-3.88-3.88a3 3 0 0 0-4.24 0l-.88.88a1 1 0 1 1-3-3l2.81-2.81a5.79 5.79 0 0 1 7.06-.87l.47.28a2 2 0 0 0 1.42.25L21 4"/><path d="m21 3 1 11h-2"/><path d="M3 3 2 14l6.5 6.5a1 1 0 1 0 3-3"/><path d="M3 4h8"/>',
    "globe": '<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/>',
    "pen": '<path d="M12 20h9"/><path d="M16.5 3.5a2.12 2.12 0 0 1 3 3L7 19l-4 1 1-4Z"/>',
    "plus": '<path d="M12 5v14"/><path d="M5 12h14"/>',
    "minus": '<path d="M5 12h14"/>',
    "target": '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
    "bulb": '<path d="M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5"/><path d="M9 18h6"/><path d="M10 22h4"/>',
    "monitor": '<rect width="20" height="14" x="2" y="3" rx="2"/><path d="M8 21h8"/><path d="M12 17v4"/>',
}
_I["phone-in"] = _I["phone"] + '<path d="M16 2v6h6"/><path d="m22 2-6 6"/>'
_I["calendar-plus"] = _I["calendar"] + '<path d="M12 14v4"/><path d="M10 16h4"/>'
_I["calendar-check"] = _I["calendar"] + '<path d="m9 16 2 2 4-4"/>'
_I["tick"] = '<path d="m5 12 5 5L20 7"/>'


def svg(name):
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
            f'stroke-linejoin="round">{_I.get(name, _I["check"])}</svg>')


def ico(name, cls=""):
    return f'<span class="ico {cls}">{svg(name)}</span>'


def e(s):
    return html.escape(str(s), quote=True)


def md(s):
    s = e(str(s))
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)


def col(f):
    return FASE_COLOR.get(f or 0, FASE_COLOR[0])


def blank_or(clave):
    v = C.precio(clave)
    return '<span class="blank">$<i></i></span>' if v == "$" else e(v)


def B(pid, *idx):
    return [P[pid]["bloques"][i] for i in idx]


# ───────────────────────── bloques
def r_encabezado(b, s):
    ky = s.get("kicker") or b["kicker"]
    ld = "" if s.get("sin_lead") or not b.get("lead") else f'<p class="ld">{md(b["lead"])}</p>'
    return f'<div><div class="ky">{e(ky)}</div><h2 class="tt">{e(b["titulo"])} <span>{e(b["acento"])}</span></h2>{ld}</div>'


def r_nota(b, s):
    tono = b.get("tono")
    c = "#3E8E5A" if tono == "resuelve" else col(s["fase"])
    nm = {"resuelve": "target", "fase": "bulb"}.get(tono, "bulb")
    return f'<div class="nota" style="--c:{c}">{ico(nm, "sm")}<p>{md(b["texto"])}</p></div>'


def r_problemas(b, s):
    its = "".join(f'<div class="card prob"><div class="n">{e(i["n"])}</div><div><h4>{e(i["titulo"])}</h4><p>{md(i["texto"])}</p></div></div>'
                  for i in b["items"])
    f = f'<div class="fuente">{e(b["fuente"])}</div>' if b.get("fuente") else ""
    return f'<div class="grid" style="grid-template-columns:1fr 1fr">{its}</div>{f}'


def r_valor(b, s):
    head = "".join(f"<th>{e(c)}</th>" for c in b["columnas"])
    rows = []
    for f in b["filas"]:
        res = ' class="res"' if len(f) > 3 and f[3] == "resultado" else ""
        su = f'<span>{e(f[2])}</span>' if f[2] else "<span></span>"
        rows.append(f'<tr{res}><td>{e(f[0])}</td><td class="ej">{e(f[1])}</td><td class="su">{su}</td></tr>')
    tit = f'<div class="bt">{e(b["titulo"])}</div>' if b.get("titulo") else ""
    return (f'<div class="valor">{tit}<table><thead><tr>{head}</tr></thead><tbody>{"".join(rows)}</tbody></table>'
            f'<div class="vpie">{md(b["pie"])}</div></div>')


def _fan(n, side):
    ys = [(i + 0.5) / n * 100 for i in range(n)]
    paths = []
    for y in ys:
        if side == "in":
            paths.append(f'<path d="M0 {y:.1f} C 50 {y:.1f}, 50 50, 100 50"/>')
        else:
            paths.append(f'<path d="M0 50 C 50 50, 50 {y:.1f}, 100 {y:.1f}"/>')
    return (f'<svg class="eslines" viewBox="0 0 100 100" preserveAspectRatio="none" fill="none" stroke="#B9AE9B" '
            f'stroke-width="2" vector-effect="non-scaling-stroke">{"".join(paths).replace("/>", " vector-effect=\"non-scaling-stroke\"/>")}</svg>')


def r_esquema(b, s):
    def item(i):
        return f'<div class="esi" style="--c:{col(i["fase"])}">{ico(i["icono"], "sm")}<div><h4>{e(i["titulo"])}</h4><p>{md(i["texto"])}</p></div></div>'
    ce = b["centro"]
    lis = "".join(f"<li>{md(x)}</li>" for x in ce["items"])
    ent, sal = b["entradas"], b["salidas"]
    return f'''<div class="esq">
<div class="escol"><div class="bt">{e(b["entradas_titulo"])}</div>{"".join(item(i) for i in ent)}</div>
<div style="padding-top:30px">{_fan(len(ent), "in")}</div>
<div class="escen" style="--c:{col(ce["fase"])}">{ico(ce["icono"])}<h3>{e(ce["titulo"])}</h3><ul>{lis}</ul></div>
<div style="padding-top:30px">{_fan(len(sal), "out")}</div>
<div class="escol"><div class="bt">{e(b["salidas_titulo"])}</div>{"".join(item(i) for i in sal)}</div>
</div><div class="pie">{md(b["pie"])}</div>'''


def r_recorrido(b, s):
    pasos = b["pasos"]
    st = []
    for i, p in enumerate(pasos):
        lab = f'<div class="lab {"up" if i % 2 == 0 else "dn"}">{e(p["texto"])}</div>'
        st.append(f'<div class="rstep" style="--c:{col(p["fase"])}">{lab}<div class="dot">{i + 1}</div></div>')
    fases = sorted({p["fase"] for p in pasos})
    ley = "".join(f'<span style="--c:{col(f)}"><i></i>Fase {f} · {e(FASE_SOLO[f])}</span>' for f in fases)
    return (f'<div class="reco"><div class="bt">{e(b["titulo"])}</div><div class="rtrack" style="--n:{len(pasos)}">{"".join(st)}</div>'
            f'<div class="leyenda">{ley}</div></div>')


def r_resuelve(b, s):
    head = ('<div class="rsh"><span></span><span>El problema</span><span></span><span>Cómo se resuelve</span><span></span>'
            '<span>Lo que usted ve</span></div>')
    rows = "".join(f'''<div class="rsr" style="--c:{col(f["fase"])}"><div class="rsn"><small>FASE</small>{f["fase"]}</div>
<p>{md(f["problema"])}</p><div class="ar">→</div><p>{md(f["solucion"])}</p><div class="ar">→</div><p class="res">{md(f["resultado"])}</p></div>'''
                   for f in b["filas"])
    return f'<div class="rsv">{head}{rows}</div>'


def r_flujo(b, s):
    its = []
    for n, i in enumerate(b["items"], 1):
        alt = ""
        if i.get("alt"):
            a = i["alt"]
            alt = (f'<div class="obien">{e(UI["o_bien"]).upper()}</div><div class="altc">{ico(a["icono"], "sm")}'
                   f'<div><h4>{e(a["titulo"])}</h4><p>{md(a["texto"])}</p></div></div>')
        its.append(f'''<div class="fst"><span class="ico solid">{svg(i["icono"])}<span class="num">{n:02d}</span></span>
<h4>{e(i["titulo"])}</h4><p>{md(i["texto"])}</p>{alt}</div>''')
    pie = f'<div class="fpie"><span>{svg("check")}{md(b["pie"])}</span></div>' if b.get("pie") else ""
    pie = pie.replace("<svg ", '<svg width="22" height="22" ')
    return f'<div class="flujo"><div class="bt">{e(b["titulo"])}</div><div class="steps" style="--n:{len(its)}">{"".join(its)}</div>{pie}</div>'


def r_tarjetas(b, s):
    n = b.get("cols", 3)
    its = "".join(f'<div class="card top">{ico(i["icono"])}<h4>{e(i["titulo"])}</h4><p>{md(i["texto"])}</p></div>' for i in b["items"])
    f = f'<div class="fuente">{e(b["fuente"])}</div>' if b.get("fuente") else ""
    return f'<div class="grid" style="grid-template-columns:repeat({n},1fr)">{its}</div>{f}'


def r_stats(b, s):
    cs = ["#2F7E99", "#B5852F", "#45803F", "#C0602E"]
    its = "".join(f'<div class="stat" style="--c:{cs[k % 4]}"><b>{e(a)}</b><span>{md(x)}</span></div>' for k, (a, x) in enumerate(b["items"]))
    f = f'<div class="fuente">{e(b["fuente"])}</div>' if b.get("fuente") else ""
    return f'<div><div class="stats">{its}</div>{f}</div>'


def r_tablero(b, s):
    gs = []
    for g in b["grupos"]:
        k = "".join(f'<div><b>{e(v)}</b><span>{e(lbl)}</span></div>' for lbl, v in g["items"])
        gs.append(f'<div class="tg" style="--c:{col(g["fase"])}"><h5><span>{e(g["titulo"])}</span><small>Fase {g["fase"]}</small></h5><div class="tk">{k}</div></div>')
    pie = f'<div class="mpie">{md(b["pie"])}</div>' if b.get("pie") else ""
    return f'''<div class="maq tab"><div class="mtop"><span class="mdots"><i></i><i></i><i></i></span><span class="mtit">{e(b["titulo"])}</span>
<span class="mej">{e(UI["ejemplo"])}</span></div><div class="tgr">{"".join(gs)}</div>{pie}</div>'''


def r_maqueta(b, s):
    head = "".join(f"<th>{e(c)}</th>" for c in b["columnas"])
    rows = []
    for f in b["filas"]:
        tds = []
        for j, v in enumerate(f):
            if j == b.get("estado_col"):
                k = "ok" if "✓" in v else ("warn" if "⏳" in v else "info")
                tds.append(f'<td><span class="est {k}">{e(v)}</span></td>')
            else:
                tds.append(f"<td>{e(v)}</td>")
        rows.append("<tr>" + "".join(tds) + "</tr>")
    if b.get("total"):
        rows.append('<tr class="tot">' + "".join(f"<td>{e(v)}</td>" for v in b["total"]) + "</tr>")
    pie = f'<div class="mpie">{md(b["pie"])}</div>' if b.get("pie") else ""
    return f'''<div class="maq"><div class="mtop"><span class="mdots"><i></i><i></i><i></i></span><span class="mtit">{e(b["titulo"])}</span>
<span class="mej">{e(UI["ejemplo"])}</span></div><table><thead><tr>{head}</tr></thead><tbody>{"".join(rows)}</tbody></table>{pie}</div>'''


def r_ramas(b, s):
    o = b["origen"]
    tone = {"agendo": "#3E8E5A", "cotizo": "#B5852F", "seguimiento": "#2F7E99", "no": "#7D8590"}
    rows = []
    for op in b["opciones"]:
        c = tone.get(op.get("clave"), "#2F7E99")
        lis = "".join(f"<span>{md(d)}</span>" for d in op["dispara"])
        rows.append(f'<div class="rrow" style="--c:{c}"><div class="rtag">{svg(op["icono"])}{e(op["etiqueta"])}</div>'
                    f'<div class="ar">→</div><div class="rlist">{lis}</div></div>')
    return f'''<div class="ramas"><div class="rori">{ico(o["icono"])}<h4>{e(o["titulo"])}</h4><p>{md(o["texto"])}</p></div>
<div style="height:100%">{_fan(len(rows), "out")}</div><div class="rrows"><div class="bt" style="margin:0 0 -4px 0">{e(UI["dispara"])}</div>{"".join(rows)}</div></div>'''


def r_gana(b, s):
    its = "".join(f"<div>{md(i)}</div>" for i in b["items"])
    return f'<div><div class="gtit">Lo que usted gana</div><div class="gana">{its}</div></div>'


def r_cierre(b, s):
    f = b["fase"]
    lis = "".join(f'<li>{svg("check")}<span>{md(i)}</span></li>' for i in b["incluye"])
    nf = C.NOTAS_FASE
    notas = (f'<div class="npills"><div class="npill"><div><b>+</b>{e(nf["agregar"])}</div><div class="ln"></div></div>'
             f'<div class="npill"><div><b class="q">−</b>{e(nf["quitar"])}</div><div class="ln"></div></div></div>')
    return f'''<div class="cierre" style="--c:{col(f)};--pl:{FASE_LUZ[f]}">
<div class="cinc"><div class="bt">{e(UI["incluye"])}</div><ul>{lis}</ul><div class="bt" style="margin:22px 0 0">{e(UI["notas_titulo"])}</div>{notas}</div>
<div class="precio"><div class="l">{e(UI["inversion_fase"])}</div><div class="fn">{e(UI["fase_nombre"][f])}</div>
<div class="pp">{blank_or(b["precio_clave"])}</div><div class="pu">{e(UI["pago_unico"]).upper()}</div><hr>
<div class="ppg">{e(b["pagos"])}</div><div class="tm"><b>{e(UI["tiempo"]).upper()}</b>{md(b["tiempo"])}</div>
<div class="dec"><span><span class="box"></span>{e(UI["si"])}</span><span><span class="box"></span>{e(UI["no"])}</span></div></div></div>'''


def r_inv_fases(b, s):
    rows = "".join(f'''<div class="irow" style="--c:{col(f["fase"])}"><div class="n">{f["fase"]}</div>
<div class="tx"><h4>{e(f["titulo"])}</h4><p>{md(f["desc"])}</p></div>
<div class="pr"><span class="pv">{blank_or(f["precio_clave"])}</span><small>{e(UI["pago_unico"]).upper()}</small></div>
<div class="idec"><span><span class="box"></span>{e(UI["si"])}</span><span><span class="box"></span>{e(UI["no"])}</span></div></div>''' for f in b["filas"])
    return f'<div class="inv">{rows}</div>'


def r_inv_mensual(b, s):
    m = b["mensual"][0]
    v = C.precio(m["precio_clave"])
    notas = "".join(f'<li>{svg("check")}<span>{md(n)}</span></li>' for n in b.get("notas", []))
    return f'''<div class="mens"><div><div class="bt" style="color:rgba(255,255,255,.55)">Mensualidad del sistema</div><h4>{e(m["titulo"])}: todo el sistema funcionando</h4><p>{md(m["desc"])}</p></div>
<div><div class="pp">{e(v)}<small>{e(UI["por_mes"])}</small></div><div class="dec"><span><span class="box"></span>{e(UI["si"])}</span><span><span class="box"></span>{e(UI["no"])}</span></div></div></div>
<ul class="inotas">{notas}</ul>'''


def r_mejoras(b, s):
    its = "".join(f'<div class="card top" style="display:flex;gap:20px;align-items:flex-start;padding:22px 26px">{ico(i["icono"])}<div><h4 style="margin-top:2px">{e(i["titulo"])}</h4><p>{md(i["texto"])}</p></div></div>' for i in b["ideas"])
    return (f'<div class="grid" style="grid-template-columns:1fr 1fr;gap:18px">{its}</div>'
            f'<div class="libre"><div class="nq"><span class="sg">+</span>Sus ideas</div><div class="rule"></div></div>')


def r_preguntas(b, s):
    out = []
    for g in b["grupos"]:
        f = g.get("fase", 0)
        c = col(f) if f else "#8A8378"
        if f:
            head = f'<div class="pgh"><div class="n">{f}</div><div><small>Fase {f}</small><h4>{e(FASE_SOLO[f])}</h4></div></div>'
        else:
            head = f'<div class="pgh"><div class="n gen">{svg(g.get("icono", "user"))}</div><div><h4>{e(g.get("titulo", ""))}</h4></div></div>'
        dec = ""
        if g.get("decide"):
            ops = "".join(f'<span><span class="box"></span>{e(o)}</span>' for o in b["opciones"])
            dec = f'<div class="pdec">{e(b["decide"])} {ops}</div>'
        qs = "".join(f'<div class="pq">{e(q)}</div>' for q in g["preguntas"])
        out.append(f'<div class="pg" style="--c:{c}">{head}{dec}{qs}</div>')
    return f'<div class="pgs">{"".join(out)}</div>'


def r_libreta(b, s):
    cs = ["#3E8E5A", "#C0602E", "#2F7E99"]
    cols = []
    for k, c in enumerate(b["columnas"]):
        sg = e(c["signo"]) if c.get("signo") else svg(c.get("icono", "pen"))
        cols.append(f'<div class="lcol" style="--c:{cs[k % 3]}"><div class="nq"><span class="sg">{sg}</span>{e(c["titulo"])}</div><div class="rule"></div></div>')
    pie = f'<div class="lpie">{svg("doc")}{md(b["pie"])}</div>' if b.get("pie") else ""
    return f'<div class="libreta">{"".join(cols)}</div>{pie}'


R = {k[2:]: v for k, v in globals().items() if k.startswith("r_")}


# ───────────────────────── plan de diapositivas
ENC_RECO = {"t": "encabezado", "kicker": "Cómo funciona todo junto", "titulo": "El camino de un cliente,",
            "acento": "de la puerta de su casa a su siguiente servicio.",
            "lead": "Cada paso lo mueve el sistema. Usted solo ve que avanza."}
INV = P["inversion"]["bloques"]
ENC_INV2 = {"t": "encabezado", "kicker": "Inversión · mensualidad", "titulo": "Un solo pago al mes,",
            "acento": "todo funcionando.", "lead": "Cubre el sistema completo para usted y 3 trabajadores, con las fases que usted vaya activando."}


DIAG_BASE = {"t": "tarjetas", "cols": 3, "items": [
    {"icono": "repeat", "titulo": "Clientes con membresía", "texto": "Mantenimiento mensual y anual: trabajo que se repite todo el año."},
    {"icono": "map-pin", "titulo": "Lodi, Stockton y Galt", "texto": "Y las ciudades vecinas, con rutas que se pueden ordenar por zona."},
    {"icono": "users", "titulo": "Usted y 3 trabajadores", "texto": "Un equipo en campo todos los días que necesita saber a dónde ir."}]}


def S(fase, bloques, **kw):
    return dict(fase=fase, bloques=bloques, **kw)


def DIV(f):
    return dict(fase=f, tipo="div")


SLIDES = [
    dict(fase=0, tipo="portada"),
    S(0, B("diagnostico", 0, 1) + [DIAG_BASE]),
    S(0, B("diagnostico", 2, 3)),
    S(0, B("encontramos", 0, 1, 2)),
    S(0, B("temporada", 0, 1, 2)),
    S(0, B("valor", 0, 1, 2)),
    S(0, B("esquema", 0, 1)),
    S(0, [ENC_RECO, B("esquema", 2)[0]]),
    S(0, B("tablero", 0, 1, 2)),
    S(0, B("resuelve", 0, 1)),
    DIV(1),
    S(1, B("f1-agenda", 0, 1, 2)),
    S(1, B("f1-agenda", 0, 3), sin_lead=True),
    S(1, B("f1-direccion", 0, 1)),
    S(1, B("f1-direccion", 0, 2, 3), sin_lead=True),
    S(1, B("f1-cierre", 0, 1, 2)),
    DIV(2),
    S(2, B("f2-clientes", 0, 1, 2)),
    S(2, B("f2-membresias", 0, 1)),
    S(2, B("f2-membresias", 0, 2), sin_lead=True),
    S(2, B("f2-cierre", 0, 1, 2)),
    DIV(3),
    S(3, B("f3-captacion", 0, 2, 1)),
    S(3, B("f3-seguimiento", 0, 1)),
    S(3, B("f3-seguimiento", 0, 2), sin_lead=True),
    S(3, B("f3-cierre", 0, 1, 2)),
    DIV(4),
    S(4, B("f4-agente", 0, 2, 1)),
    S(4, B("f4-agente", 0, 3), sin_lead=True),
    S(4, B("f4-seguimiento", 0, 1)),
    S(4, B("f4-seguimiento", 0, 2), sin_lead=True),
    S(4, B("f4-cierre", 0, 1, 2)),
    DIV(5),
    S(5, B("f5-campo", 0, 2, 1)),
    S(5, B("f5-campo", 0, 3), sin_lead=True),
    S(5, B("f5-cierre", 0, 1, 2)),
    S(0, [INV[0], dict(INV[1], t="inv_fases")]),
    S(0, [ENC_INV2, dict(INV[1], t="inv_mensual")]),
    S(0, B("mejoras", 0, 1)),
    dict(fase=0, tipo="contacto"),
    S(0, B("reunion-preguntas-1", 0, 1)),
    S(0, B("reunion-preguntas-2", 0, 1)),
    S(0, B("reunion-notas", 0, 1)),
]

# kicker "Fase n · Nombre · i de N" en las diapositivas de cada fase
for f in range(1, 6):
    lst = [s for s in SLIDES if s.get("fase") == f and s.get("tipo") is None]
    for i, s in enumerate(lst, 1):
        s["kicker"] = f'{UI["fase_nombre"][f]} · {i} de {len(lst)}'
    div = next(s for s in SLIDES if s.get("tipo") == "div" and s["fase"] == f)
    div["lista"] = []
    for s in lst:
        enc = s["bloques"][0]
        t = f'{enc["titulo"]} {enc["acento"]}'
        if t not in div["lista"]:
            div["lista"].append(t)

TOTAL = len(SLIDES)


def header(s, dark=False):
    f = s.get("fase", 0)
    if f:
        chip = f'<span class="chip" style="--c:{col(f)}"><i></i>{e(UI["fase_nombre"][f])}</span>'
    else:
        chip = f'<span class="chip">{e(UI["badge"])}</span>'
    return (f'<div class="sh"><div class="brand"><div class="adl"><span>ad<b>s</b>ync</span><small>ai marketing agency</small></div>'
            f'<div class="ctile">{CLIENTE_INICIALES}</div></div>{chip}</div>')


def footer(n):
    return f'<div class="sf"><span>{e(PIE)}</span><span>{e(UI["pie_der"])}<b>{n} / {TOTAL}</b></span></div>'


def slide(s, n):
    t = s.get("tipo")
    f = s.get("fase", 0)
    if t == "portada":
        h = P["portada"]["bloques"][0]
        chips = "".join(f'<div class="cchip" style="--c:{FASE_LUZ[k]}"><small>FASE {k}</small><span>{e(FASE_SOLO[k])}</span></div>' for k in range(1, 6))
        body = f'''<div class="cov"><div class="ky">{e(h["kicker"])}</div><h1>{e(h["titulo"])}<br><span>{e(h["acento"])}</span></h1>
<p class="tx">{md(h["texto"])}</p><div class="para"><span>{md(h["para"])}</span></div><div class="cchips">{chips}</div></div>'''
        return f'<section class="slide dark" id="s{n}">{header(s, True)}<div class="sb">{body}</div>{footer(n)}</section>'
    if t == "contacto":
        c = P["mejoras"]["bloques"][2]
        bars = "".join(f'<i style="--c:{FASE_COLOR[k]}"></i>' for k in range(1, 6))
        body = f'''<div class="cto"><div><h2>{e(c["titulo"]).replace(", ", ",<br>")}</h2><p class="sub">{e(c["sub"])}</p>
<div class="nm">{e(c["nombre"])}</div>
<div class="ci tel">{ico("phone", "sm")}{e(c["tel"])}</div><div class="ci">{ico("mail", "sm")}{e(c["correo"])}</div></div>
<div class="cbox"><div class="big">{CLIENTE_INICIALES}</div><div class="x">×</div><div class="adl"><span>ad<b>s</b>ync</span><small>ai marketing agency</small></div></div>
<div class="cbars">{bars}</div></div>'''
        return f'<section class="slide dark" id="s{n}">{header(s, True)}<div class="sb">{body}</div>{footer(n)}</section>'
    if t == "div":
        icos = "".join(ico(i) for i in FASE_ICONOS[f])
        lis = "".join(f'<li><b>{k:02d}</b>{e(x)}</li>' for k, x in enumerate(s["lista"], 1))
        body = f'''<div class="dv"><div class="big">{f}</div><div><div class="ky">Fase {f}</div>
<h2>{e(FASE_SOLO[f])}</h2><div class="icos">{icos}</div><ol>{lis}</ol></div></div>'''
        return f'<section class="slide div" id="s{n}" style="--c:{col(f)}"><div class="wm">S</div>{header(s)}<div class="sb">{body}</div>{footer(n)}</section>'
    body = "".join(R[b["t"]](b, s) for b in s["bloques"])
    return f'<section class="slide" id="s{n}" style="--c:{col(f)}">{header(s)}<div class="sb"><div class="bi">{body}</div></div>{footer(n)}</section>'


CSS = (pathlib.Path(__file__).resolve().parent / "presentacion.css").read_text(encoding="utf-8")
slides = "\n".join(slide(s, i + 1) for i, s in enumerate(SLIDES))
doc = f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(UI["titulo_doc"])} · Presentación</title><style>{CSS}</style></head>
<body>
<div class="stage" id="stage">
{slides}
</div>
<div class="hint" id="hint">{e(UI["nav_ayuda"])}</div>
<script>
(function(){{
  var S=[].slice.call(document.querySelectorAll('.slide')), i=0, stage=document.getElementById('stage');
  if(location.search.indexOf('all')>=0) document.body.classList.add('all');
  // si una diapositiva no cabe, se achica un poco su contenido
  function fit(){{
    S.forEach(function(s){{
      var sb=s.querySelector('.sb'), bi=s.querySelector('.bi'); if(!bi) return;
      var z=1, over=function(){{ return bi.scrollHeight>bi.clientHeight+1; }};
      while(over() && z>0.8){{ z-=0.02; bi.style.zoom=z.toFixed(2); }}
      if(!bi.querySelector('.rule,.pgs')){{
        while(z<1.55){{ bi.style.zoom=(z+0.02).toFixed(2); if(over()){{ bi.style.zoom=z.toFixed(2); break; }} z+=0.02; }}
      }}
    }});
    window.__fitted=true;
  }}
  function scale(){{
    if(document.body.classList.contains('all')) return;
    var k=Math.min(innerWidth/1920, innerHeight/1080);
    stage.style.transform='scale('+k+') translate(-50%,-50%)';
  }}
  function go(n){{
    i=Math.max(0,Math.min(S.length-1,n));
    S.forEach(function(s,j){{ s.classList.toggle('on', j===i); }});
    if(history.replaceState) history.replaceState(null,'','#'+(i+1));
  }}
  addEventListener('keydown',function(ev){{
    var k=ev.key;
    if(k==='ArrowRight'||k==='PageDown'||k===' ') {{ go(i+1); ev.preventDefault(); }}
    else if(k==='ArrowLeft'||k==='PageUp') {{ go(i-1); ev.preventDefault(); }}
    else if(k==='Home') go(0); else if(k==='End') go(S.length-1);
    else if(k==='f'||k==='F') {{ if(!document.fullscreenElement) document.documentElement.requestFullscreen&&document.documentElement.requestFullscreen(); else document.exitFullscreen(); }}
  }});
  addEventListener('click',function(ev){{ if(document.body.classList.contains('all')) return; go(ev.clientX>innerWidth/2?i+1:i-1); }});
  addEventListener('resize',scale);
  var h=parseInt((location.hash||'#1').slice(1),10); go(isNaN(h)?0:h-1); scale();
  (document.fonts?document.fonts.ready:Promise.resolve()).then(fit);
}})();
</script>
</body></html>'''
out.write_text(doc, encoding="utf-8")
print("ok", out, TOTAL, "diapositivas")
