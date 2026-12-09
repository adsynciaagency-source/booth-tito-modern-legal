#!/usr/bin/env python3
"""Historias (Instagram / Facebook, 1080x1920) — "El sistema de una plomería, por dentro".

Contenido de AdSync para redes: una plomería de ejemplo (ficticia) recorre el sistema paso a paso,
de la primera llamada al mantenimiento que regresa solo. 22 historias en 8 capítulos.
Uso: python3 -I render_historias.py <salida.html>
Ver en pantalla: ← → (o clic). ?all muestra todas. Zona segura: 250 px arriba y abajo libres (Instagram).
"""
import html
import pathlib
import re
import sys

out = pathlib.Path(sys.argv[1])

_I = {
    "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/>',
    "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
    "user": '<path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
    "bot": '<path d="M12 8V4H8"/><rect width="16" height="12" x="4" y="8" rx="2"/><path d="M2 14h2"/><path d="M20 14h2"/><path d="M15 13v2"/><path d="M9 13v2"/>',
    "calendar": '<rect width="18" height="18" x="3" y="4" rx="2"/><path d="M16 2v4"/><path d="M8 2v4"/><path d="M3 10h18"/>',
    "doc": '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M10 9H8"/><path d="M16 13H8"/><path d="M16 17H8"/>',
    "mail": '<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>',
    "message": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
    "bell": '<path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/>',
    "check": '<circle cx="12" cy="12" r="10"/><path d="m9 12 2 2 4-4"/>',
    "tick": '<path d="m5 12 5 5L20 7"/>',
    "map-pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>',
    "camera": '<path d="M14.5 4h-5L7 7H4a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-3l-2.5-3z"/><circle cx="12" cy="13" r="3"/>',
    "star": '<path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01z"/>',
    "shield": '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/>',
    "chart": '<path d="M3 3v18h18"/><path d="M18 17V9"/><path d="M13 17V5"/><path d="M8 17v-3"/>',
    "clipboard": '<rect width="8" height="4" x="8" y="2" rx="1"/><path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"/><path d="M12 11h4"/><path d="M12 16h4"/><path d="M8 11h.01"/><path d="M8 16h.01"/>',
    "repeat": '<path d="m17 2 4 4-4 4"/><path d="M3 11v-1a4 4 0 0 1 4-4h14"/><path d="m7 22-4-4 4-4"/><path d="M21 13v1a4 4 0 0 1-4 4H3"/>',
    "house": '<path d="m3 9 9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/>',
    "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
    "globe": '<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/>',
    "pen": '<path d="M12 20h9"/><path d="M16.5 3.5a2.12 2.12 0 0 1 3 3L7 19l-4 1 1-4Z"/>',
    "wrench": '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>',
    "headset": '<path d="M3 14h3a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-7a9 9 0 0 1 18 0v7a2 2 0 0 1-2 2h-1a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2h3"/><path d="M21 16v2a4 4 0 0 1-4 4h-5"/>',
    "droplet": '<path d="M12 22a7 7 0 0 0 7-7c0-2-1-3.9-3-5.5s-3.5-4-4-6.5c-.5 2.5-2 4.9-4 6.5C6 11.1 5 13 5 15a7 7 0 0 0 7 7z"/>',
    "package": '<path d="M16.5 9.4 7.55 4.24"/><path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"/><path d="M3.27 6.96 12 12.01l8.73-5.05"/><path d="M12 22.08V12"/>',
    "file-check": '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="m9 15 2 2 4-4"/>',
    "dollar": '<path d="M12 2v20"/><path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/>',
    "lock": '<rect width="18" height="11" x="3" y="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
    "folder": '<path d="M20 20a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.9a2 2 0 0 1-1.69-.9L9.6 3.9A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2Z"/>',
    "link": '<path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/>',
    "hard-hat": '<path d="M2 18a1 1 0 0 0 1 1h18a1 1 0 0 0 1-1v-2a1 1 0 0 0-1-1H3a1 1 0 0 0-1 1v2z"/><path d="M10 10V5a1 1 0 0 1 1-1h2a1 1 0 0 1 1 1v5"/><path d="M4 15v-3a6 6 0 0 1 6-6"/><path d="M14 6a6 6 0 0 1 6 6v3"/>',
    "crown": '<path d="m2 4 3 12h14l3-12-6 7-4-7-4 7-6-7zm3 16h14"/>',
    "eye": '<path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7Z"/><circle cx="12" cy="12" r="3"/>',
    "megaphone": '<path d="m3 11 18-5v12L3 14v-3z"/><path d="M11.6 16.8a3 3 0 1 1-5.8-1.6"/>',
    "list": '<path d="m3 17 2 2 4-4"/><path d="m3 7 2 2 4-4"/><path d="M13 6h8"/><path d="M13 12h8"/><path d="M13 18h8"/>',
    "alert": '<path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3"/><path d="M12 9v4"/><path d="M12 17h.01"/>',
    "card": '<rect width="20" height="14" x="2" y="5" rx="2"/><path d="M2 10h20"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2"/><path d="M12 20v2"/><path d="m4.93 4.93 1.41 1.41"/><path d="m17.66 17.66 1.41 1.41"/><path d="M2 12h2"/><path d="M20 12h2"/><path d="m6.34 17.66-1.41 1.41"/><path d="m19.07 4.93-1.41 1.41"/>',
    "zap": '<path d="M4 14a1 1 0 0 1-.78-1.63l9.9-10.2a.5.5 0 0 1 .86.46l-1.92 6.02A1 1 0 0 0 13 10h7a1 1 0 0 1 .78 1.63l-9.9 10.2a.5.5 0 0 1-.86-.46l1.92-6.02A1 1 0 0 0 11 14z"/>',
    "wind": '<path d="M17.7 7.7a2.5 2.5 0 1 1 1.8 4.3H2"/><path d="M9.6 4.6A2 2 0 1 1 11 8H2"/><path d="M12.6 19.4A2 2 0 1 0 14 16H2"/>',
    "leaf": '<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10Z"/><path d="M2 21c0-3 1.85-5.36 5.08-6C9.5 14.52 12 13 13 12"/>',
    "hammer": '<path d="m15 12-8.373 8.373a1 1 0 1 1-3-3L12 9"/><path d="m18 15 4-4"/><path d="m21.5 11.5-1.914-1.914A2 2 0 0 1 19 8.172V7l-2.26-1.265a6 6 0 0 0-2.588-.733H12l1 1v1.5"/>',
    "arrow-down": '<path d="M12 5v14"/><path d="m19 12-7 7-7-7"/>',
    "play": '<polygon points="6 3 20 12 6 21 6 3"/>',
    "login": '<path d="M15 3h4a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2h-4"/><path d="m10 17 5-5-5-5"/><path d="M15 12H3"/>',
    "nav": '<polygon points="3 11 22 2 13 21 11 13 3 11"/>',
    "flame": '<path d="M8.5 14.5A2.5 2.5 0 0 0 11 12c0-1.38-.5-2-1-3-1.072-2.143-.224-4.054 2-6 .5 2.5 2 4.9 4 6.5 2 1.6 3 3.5 3 5.5a7 7 0 1 1-14 0c0-1.153.433-2.294 1-3a2.5 2.5 0 0 0 2.5 2.5z"/>',
}
_I["phone-in"] = _I["phone"] + '<path d="M16 2v6h6"/><path d="m22 2-6 6"/>'
_I["calendar-plus"] = _I["calendar"] + '<path d="M12 14v4"/><path d="M10 16h4"/>'
_I["calendar-check"] = _I["calendar"] + '<path d="m9 16 2 2 4-4"/>'


def svg(n):
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
            f'stroke-linejoin="round">{_I[n]}</svg>')


def e(s):
    return html.escape(str(s), quote=True)


def md(s):
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", e(s))


def ico(n, cls="ic", c=None):
    st = f' style="--ic:{c}"' if c else ""
    return f'<span class="{cls}"{st}>{svg(n)}</span>'


def head(ky, h, acc, ld=None, cls=""):
    ldh = f'<p class="ld">{md(ld)}</p>' if ld else ""
    return f'<div class="{cls}"><div class="ky">{e(ky)}</div><h1 class="h">{e(h)} <span>{e(acc)}</span></h1>{ldh}</div>'


def pts(items):
    return '<ul class="pts">' + "".join(f'<li>{svg("tick")}<span>{md(i)}</span></li>' for i in items) + "</ul>"


def pnl(title, body, tag="Ejemplo"):
    return (f'<div class="pnl"><div class="ptop"><span class="dots"><i></i><i></i><i></i></span><b>{e(title)}</b>'
            f'<em>{e(tag)}</em></div><div class="pbd">{body}</div></div>')


def phone(body):
    return f'<div class="phone"><div class="scr"><div class="notch"></div>{body}</div></div>'


def li(icon, t, p, tag=None, tone="info", c=None):
    tg = f'<span class="tg {tone}">{e(tag)}</span>' if tag else "<span></span>"
    st = f' style="--lc:{c}"' if c else ""
    return f'<div class="li"{st}>{ico(icon, "ic sm")}<div><h5>{e(t)}</h5><p>{md(p)}</p></div>{tg}</div>'


# colores por capítulo (mismos tonos del deck de propuestas)
C = {0: "#5BC6E0", 1: "#EE8A55", 2: "#F0C987", 3: "#5BC6E0", 4: "#E7B556", 5: "#86C978", 6: "#C59BE3", 7: "#6FD3B0", 8: "#EE8A55"}
CAP = {0: "Serie · El sistema por dentro", 1: "Cap. 1 · La plomería", 2: "Cap. 2 · El mapa", 3: "Cap. 3 · La llamada",
       4: "Cap. 4 · La venta", 5: "Cap. 5 · El proyecto", 6: "Cap. 6 · Los 4 paneles", 7: "Cap. 7 · Después del trabajo",
       8: "Cap. 8 · El resultado"}

H = []  # (capítulo, html del cuerpo, clase extra)


def add(cap, body, cls=""):
    H.append((cap, body, cls))


# ───────────────────────── 01 · PORTADA
cadena = [("phone-in", "Llamada", 3), ("calendar", "Agenda", 3), ("doc", "Cotización", 4), ("package", "Materiales", 5),
          ("file-check", "Permisos", 5), ("dollar", "Cobro", 7), ("star", "Reseña", 7), ("repeat", "Regresa", 7)]
add(0, head("Así funciona por dentro", "Una plomería que no pierde", "ni una llamada.",
            "Te enseño, paso a paso, el sistema que conecta al dueño, la oficina, las cuadrillas y el cliente.", "hero")
    + '<div class="chain">' + "".join(
        f'<div class="cn" style="--ic:{C[c]}">{ico(i)}<b>{k:02d}</b><span>{e(t)}</span></div>'
        for k, (i, t, c) in enumerate(cadena, 1)) + "</div>"
    + '<div class="serie">8 capítulos<i></i>Empresa de ejemplo</div>')

# ───────────────────────── 02 · LOS PERSONAJES
gente = [("crown", "El dueño", "Miguel", "Quiere saber cuánto gana en cada trabajo, sin llamar a nadie.", "#E7B556", False),
         ("headset", "La oficina", "Laura", "Contesta, agenda, cotiza y cobra. Todo al mismo tiempo.", "#5BC6E0", False),
         ("hard-hat", "Cuadrilla A", "Jorge y Luis", "Calentadores, fugas y drenajes.", "#86C978", False),
         ("wrench", "Cuadrilla B", "Raúl y Sergio", "Baños nuevos y líneas de gas.", "#86C978", False),
         ("house", "La clienta", "Sra. López", "Quiere saber a qué hora llegan y cuánto le va a costar.", "#C59BE3", False),
         ("bot", "El nuevo del equipo", "Asistente con IA", "Contesta el teléfono de día, de noche y en fin de semana.", "#6FD3B0", True)]
add(1, head("Los personajes", "Conoce la plomería", "de Miguel.", "Seis personas, dos camionetas y mucho trabajo.")
    + '<div class="who">' + "".join(
        f'<div class="wc{" new" if nw else ""}" style="--ic:{c}">{ico(i)}<small>{e(r)}</small><h4>{e(n)}</h4><p>{e(t)}</p></div>'
        for i, r, n, t, c, nw in gente) + "</div>")


def gaps(items):
    return '<div class="gaps">' + "".join(
        f'<div class="gp">{ico(i)}<div><h4>{e(t)}</h4><p>{e(p)}</p><em>{e(m)}</em></div></div>' for i, t, p, m in items) + "</div>"


# ───────────────────────── 03-04 · LOS HUECOS
add(1, head("Los huecos · 1 de 2", "Dónde se le va", "el tiempo hoy.")
    + '<div class="stat"><b>1 de 4</b><p>llamadas a negocios de servicio en casa no se contesta.<small>Fuente: Invoca, 2024</small></p></div>'
    + gaps([("phone", "Llamadas sin contestar", "Están debajo de un fregadero o ya es de noche. El cliente le llama al siguiente plomero de Google.", "Trabajo perdido"),
            ("doc", "Cotizaciones que nadie sigue", "Se mandan y se olvidan. Gana el que sí le volvió a hablar.", "Ventas perdidas"),
            ("package", "Vueltas a la tienda", "Faltó una válvula. Una hora de ida y vuelta, con la cuadrilla parada.", "1 hora por vuelta"),
            ("clock", "Horas en papelitos", "Nadie sabe cuántas horas se fueron en cada trabajo.", "Nómina a ciegas")]))

add(1, head("Los huecos · 2 de 2", "Y lo que no se ve", "hasta fin de mes.")
    + gaps([("dollar", "No sabe cuánto le quedó", "Cobró $2,400 por un calentador, pero no sabe cuánto le costó.", "Precios a ojo"),
            ("file-check", "Permisos en la cabeza del dueño", "Fechas de inspección en un papel. Si se pasa una, el trabajo se atrasa.", "Trabajos atrasados"),
            ("camera", "Fotos en el celular de cada quien", "Si el cliente reclama, nadie encuentra la foto.", "Sin pruebas"),
            ("card", "Cobros que se atrasan", "Facturas a mano, días después del trabajo.", "Dinero en la calle"),
            ("repeat", "Clientes que no regresan", "Nadie les recuerda la limpieza anual del calentador.", "Ventas que se pasan")])
    + f'<div class="next">{svg("tick")}<span>Cada hueco tiene su solución en el sistema. <strong>En los siguientes capítulos te enseño cómo.</strong></span></div>')

# ───────────────────────── 05 · EL MAPA
mapa = [("phone-in", "El cliente llama o escribe", "Por teléfono, texto, Facebook o su página.", 3),
        ("bot", "Contesta Laura o el asistente con IA", "De día, de noche y en fin de semana.", 3),
        ("calendar", "La cita cae en la agenda", "En la cuadrilla correcta, con aviso al cliente.", 3),
        ("doc", "Cotización con el menú de proyectos", "Materiales, horas y precio ya cargados.", 4),
        ("wrench", "El proyecto", "Materiales, notas, fotos, horas y permisos.", 5),
        ("dollar", "Cobro, reporte y reseña", "Recibo con link para pagar y reseña en Google.", 7),
        ("repeat", "El cliente regresa", "Su próximo mantenimiento se avisa solo.", 7)]
add(2, head("El mapa completo", "Así se conecta", "todo.")
    + '<div class="mapa">' + "".join(
        f'<div class="ms" style="--ic:{C[c]}">{ico(i)}<div><b>PASO {k}</b><h4>{e(t)}</h4><p>{e(p)}</p></div></div>'
        for k, (i, t, p, c) in enumerate(mapa, 1)) + "</div>"
    + '<div class="pan4h">Y todo llega a 4 paneles</div><div class="pan4">'
    + "".join(f"<div>{svg(i)}{e(t)}</div>" for i, t in [("crown", "Dueño"), ("headset", "Oficina"), ("hard-hat", "Plomero"), ("house", "Cliente")])
    + "</div>")

# ───────────────────────── 06 · LA LLAMADA DE LAS 11 PM
add(3, head("La llamada", "11:40 PM.", "Se reventó un tubo.")
    + phone('<div class="sh1">Llamada entrante · 11:40 PM</div>'
            f'<div class="callh">{ico("bot", "ic sm")}<div><b>Contesta: asistente con IA</b><p>(209) 555-0142 · Sra. Ramírez</p></div></div>'
            '<div class="bub a"><small>Asistente</small>Plomería de Miguel, le atiende el asistente automático. Esta llamada se graba.</div>'
            '<div class="bub c"><small>Clienta</small>Se reventó un tubo debajo del lavabo. Hay agua por todos lados.</div>'
            '<div class="bub a"><small>Asistente</small>Cierre la llave de paso debajo del lavabo. Ya le aviso al plomero de guardia.</div>'
            f'<div class="alert">{ico("alert", "ic sm")}<div><b>Emergencia · Modesto</b>Aviso enviado a Jorge, de guardia.</div></div>')
    + pts(["Contesta **24/7, en inglés y español.**", "Pregunta lo necesario y pide fotos por texto.",
           "Si es emergencia, le avisa al plomero de guardia. Si no, aparta la cita."]))

# ───────────────────────── 07 · TODO POR ESCRITO
add(3, head("La llamada", "Cada llamada queda", "por escrito.")
    + pnl("Llamadas de hoy",
          '<div class="sum"><small>Sra. Ramírez · 11:40 PM · 3 min · Contestó: asistente con IA</small>'
          '<strong>Resumen:</strong> fuga debajo del lavabo de la cocina. Ya cerró la llave de paso. Cita mañana 8:00 AM con Jorge.</div>'
          '<div class="mini"><span>▶ Escuchar</span><span>Ver texto completo</span></div>'
          + li("bot", "Sra. Ramírez", "Contestó el asistente", "Agendó", "ok", "#2F7A4B")
          + li("headset", "Sr. Kim", "Contestó Laura · 9:15 AM", "Cotizó", "warn", "#9A6416")
          + li("phone", "Llamada perdida · 10:02 AM", "Se le mandó texto al momento · Laura la regresa a las 11", "Por regresar", "bad", "#A13A2C"))
    + pts(["Grabada y escrita, con un **resumen de dos líneas.**", "Sabes quién contestó y en qué quedó.",
           "Si nadie contesta, al cliente le llega un texto al momento."]))

# ───────────────────────── 08 · LA AGENDA
add(3, head("La llamada", "La cita cae sola", "en la agenda.")
    + pnl("Agenda de mañana",
          '<div class="ag"><div><h5>Cuadrilla A · Jorge y Luis</h5>'
          '<div class="ev" style="--ec:#C2412E"><b>8:00 · Fuga</b>Sra. Ramírez · Modesto</div>'
          '<div class="ev"><b>11:00 · Calentador</b>Sr. Patel · Turlock</div>'
          '<div class="ev"><b>2:30 · Drenaje</b>Sr. Kim · Ceres</div></div>'
          '<div><h5>Cuadrilla B · Raúl y Sergio</h5>'
          '<div class="ev" style="--ec:#2F7A4B"><b>8:00 a 4:00 · Baño nuevo</b>Casa López · Día 4 de 6</div></div></div>'
          '<div class="sms"><div class="bub a"><small>Texto a la Sra. Ramírez</small>Su cita: mañana 8:00 AM con Jorge.</div>'
          '<div class="btns"><span class="btn g">Confirmo</span><span class="btn l">Cambiar</span></div>'
          '<div class="bub a"><small>Mañana, 7:45 AM</small>Jorge va en camino. Llega en 15 minutos.</div></div>')
    + pts(["A la cuadrilla correcta, **por zona y tipo de trabajo.**", "El cliente confirma con un toque.",
           "Recordatorio un día antes y aviso de **“vamos en camino”.**"]))

# ───────────────────────── 09 · LA COTIZACIÓN
add(4, head("La venta", "La cotización sale", "en minutos.")
    + phone('<div class="sh1">Cotización · Sr. Patel · Turlock</div>'
            '<div class="sh2">Cambio de calentador de 50 galones</div>'
            f'<span class="chipf">{svg("list")}Sale del menú de proyectos</span>'
            '<div><div class="qrow"><span>Calentador de 50 galones</span><span>$1,150</span></div>'
            '<div class="qrow"><span>Instalación (6 horas, 2 plomeros)</span><span>$900</span></div>'
            '<div class="qrow"><span>Conexiones, válvula y correas contra sismo</span><span>$220</span></div>'
            '<div class="qrow"><span>Permiso e inspección de la ciudad</span><span>$130</span></div></div>'
            '<div class="qtot"><span>Total</span><b>$2,400</b></div>'
            '<div class="btns"><span class="btn g">Firmar y dejar depósito</span></div>')
    + pts(["Cada tipo de trabajo ya trae **materiales, horas y precio.**", "Se arma desde el celular, frente al cliente.",
           "El cliente firma y deja su depósito con un toque."]))

# ───────────────────────── 10 · SEGUIMIENTO + ANUNCIO
add(4, head("La venta", "Si no contesta,", "el sistema le sigue.")
    + '<div class="tl">'
    + '<div class="tli done"><div class="d">0</div><div><h4>Día 0 · Cotización enviada</h4><p>Por texto y correo, con el botón para firmar.</p></div></div>'
    + '<div class="tli done"><div class="d">2</div><div><h4>Día 2 · Mensaje automático</h4><div class="msg">“Sr. Patel, le dejo su cotización a la mano para cuando quiera apartar fecha.”</div></div></div>'
    + '<div class="tli now"><div class="d">5</div><div><h4>Día 5 · Contrató</h4><p>Los mensajes se detienen solos y la cita cae en la agenda.</p></div></div>'
    + '<div class="tli todo"><div class="d">10</div><div><h4>Día 10 · Último aviso</h4><p>Solo si no hubiera contestado.</p></div></div>'
    + "</div>"
    + f'<div class="ad"><div class="im">{svg("droplet")}</div><div><small>Mientras tanto · Facebook e Instagram</small>'
      '<h5>Su anuncio lo sigue</h5><p>Quien visitó la página de la plomería vuelve a ver su anuncio.</p></div></div>'
    + pts(["Mensajes a los **2, 5 y 10 días,** solos.", "Nadie tiene que acordarse de volver a llamar."]))

# ───────────────────────── 11 · MENÚ DE PROYECTOS
tiles = [("droplet", "Calentador de agua", "12 piezas · 6 h · permiso", True), ("zap", "Calentador sin tanque", "18 piezas · 9 h · permiso", False),
         ("wrench", "Cambio de tubería", "40 piezas · 3 días · permiso", False), ("arrow-down", "Drenaje principal", "15 piezas · 8 h · permiso", False),
         ("flame", "Línea de gas", "20 piezas · 6 h · permiso", False), ("house", "Baño nuevo", "60 piezas · 6 días · permiso", False)]
kit = [("Calentador de 50 galones", True), ("Conectores flexibles (2)", True), ("Válvula de alivio", True),
       ("Correas contra sismo (2)", True), ("Tubo de ventilación de 3 pulgadas", False)]
add(5, head("El proyecto", "Un menú con todo", "lo que lleva cada trabajo.")
    + '<div class="tiles">' + "".join(
        f'<div class="tile{" on" if on else ""}">{ico(i)}<h4>{e(t)}</h4><p>{e(p)}</p></div>' for i, t, p, on in tiles) + "</div>"
    + pnl("Kit · Calentador de 50 galones", '<div class="kit">' + "".join(
        f'<div class="kr{" ok" if ok else ""}"><span class="bx">{svg("tick") if ok else ""}</span><span>{e(t)}</span>'
        + ('<em class="tg ok">En la camioneta</em>' if ok else '<em class="tg warn">La oficina ya lo pidió</em>') + "</div>"
        for t, ok in kit) + "</div>")
    + pts(["Cada proyecto con su lista de **materiales, pasos y notas.**", "La cuadrilla revisa el kit antes de salir: **cero vueltas a la tienda.**"]))

# ───────────────────────── 12 · LA LIBRETA DEL PROYECTO
add(5, head("El proyecto", "Cada proyecto", "con su libreta.")
    + pnl("Baño nuevo · Casa López · Día 4 de 6",
          '<div class="tabs"><span class="on">Baño principal</span><span>Lavandería</span><span>+ Área</span></div>'
          '<div class="sum" style="border-left-color:#2F6E89"><small>Nota de Raúl · hoy 1:20 PM</small>'
          'Se cambió la válvula de la regadera. La clienta pidió la llave en negro mate.</div>'
          f'<div class="fotos"><div>{svg("camera")}Antes</div><div>{svg("camera")}Durante</div><div>{svg("camera")}Después</div></div>'
          '<div class="hrs"><div><b>Raúl · 7.5 h</b>Entrada 8:02 · salida 3:34</div><div><b>Sergio · 7.5 h</b>Entrada 8:05 · salida 3:36</div></div>'
          '<div class="money"><div><small>Materiales</small><b>38 de 60</b></div><div><small>Va costando</small><b>$3,960</b></div><div class="win"><small>Se cobra</small><b>$9,800</b></div></div>')
    + pts(["Notas, fotos y materiales **por área del proyecto.**", "Cada plomero marca entrada y salida con un toque.",
           "Todo llega a la oficina **al momento.**"]))

# ───────────────────────── 13 · PERMISOS
add(5, head("El proyecto", "Permisos sin", "fechas perdidas.")
    + '<div class="tl">'
    + f'<div class="tli done"><div class="d">{svg("tick")}</div><div><h4>Permiso solicitado · 3 de marzo</h4></div></div>'
    + f'<div class="tli done"><div class="d">{svg("tick")}</div><div><h4>Permiso aprobado · 7 de marzo</h4></div></div>'
    + f'<div class="tli done"><div class="d">{svg("tick")}</div><div><h4>Inspección preliminar · aprobada</h4><p>Con fotos de la tubería antes de cerrar la pared.</p></div></div>'
    + f'<div class="tli now"><div class="d">{svg("bell")}</div><div><h4>Inspección final · jueves 10:00 AM</h4><p>Aviso a la cuadrilla y a la clienta un día antes.</p></div></div>'
    + f'<div class="tli todo"><div class="d">{svg("lock")}</div><div><h4>Proyecto cerrado</h4></div></div>'
    + "</div>"
    + f'<div class="access"><h5>{svg("link")}Link del proyecto para</h5><div class="who2"><span>Inspector</span><span>Contratista general</span>'
      '<span>Administrador</span><span>Clienta</span></div><p>Cada quien ve solo lo que le toca: planos, fotos y fechas.</p></div>'
    + pts(["Cada permiso con **sus documentos, fechas e inspecciones.**", "Avisos a quien le toca, **antes de cada fecha.**"])
    + '<p class="nt">El trámite lo hace la plomería; el sistema lleva el control para que no se pase ninguna fecha.</p>')

# ───────────────────────── 14 · PANEL DEL DUEÑO
add(6, head("Panel 1 de 4", "Panel del dueño:", "el negocio en una pantalla.")
    + pnl("Miguel · esta semana",
          '<div class="kp"><div><b>$18,400</b><span>Vendido</span></div><div><b>$3,250</b><span>Por cobrar</span></div>'
          '<div><b>42 de 42</b><span>Llamadas contestadas</span></div><div><b>6 · ★ 4.9</b><span>Reseñas nuevas</span></div>'
          '<div><b>2 de 2</b><span>Cuadrillas en ruta hoy</span></div><div><b>5</b><span>Cotizaciones abiertas</span></div></div>'
          '<div class="sum"><small>Calentador · Sr. Patel</small>Cuánto le dejó este trabajo:</div>'
          '<div class="money"><div><small>Costó</small><b>$1,330</b></div><div><small>Cobró</small><b>$2,400</b></div><div class="win"><small>Le quedó</small><b>$1,070</b></div></div>')
    + pts(["Cuánto vendió, **cuánto le quedó en cada trabajo** y quién le debe.", "Desde su celular, sin llamar a nadie."]))

# ───────────────────────── 15 · PANEL DE LA OFICINA
add(6, head("Panel 2 de 4", "Panel de la oficina:", "nada se queda en el aire.")
    + pnl("Laura · pendientes de hoy",
          li("calendar", "Agenda de hoy", "6 trabajos · 2 cuadrillas", "Al día", "ok", "#2F7A4B")
          + li("phone", "Llamadas por regresar", "Sr. Díaz a las 11:00 AM", "2", "bad", "#A13A2C")
          + li("doc", "Cotizaciones sin respuesta", "Con seguimiento automático", "5", "warn", "#9A6416")
          + li("file-check", "Inspección final", "Jueves 10:00 AM · Casa López", "Jueves", "info", "#2F6E89")
          + li("package", "Materiales por pedir", "Tubo de ventilación de 3 pulgadas", "1", "warn", "#9A6416")
          + li("card", "Facturas vencidas", "Recordatorio enviado al cliente", "$480", "bad", "#A13A2C"))
    + pts(["Lo pendiente de todos, **en una sola lista.**", "El sistema le recuerda lo que toca hoy."]))

# ───────────────────────── 16 · PANEL DEL PLOMERO
add(6, head("Panel 3 de 4", "Panel del plomero:", "su día en el celular.")
    + phone('<div class="sh1">Hola, Jorge · hoy</div><div class="sh2">3 trabajos</div>'
            + li("nav", "8:00 · Fuga", "Sra. Ramírez · Modesto", "En camino", "ok", "#2F7A4B")
            + li("droplet", "11:00 · Calentador", "Sr. Patel · Turlock", "Kit listo", "info", "#2F6E89")
            + li("arrow-down", "2:30 · Drenaje", "Sr. Kim · Ceres", None)
            + '<div class="bgrid">'
            + f'<div>{ico("login", "ic sm")}Entrada</div><div>{ico("list", "ic sm")}Kit 12/12</div>'
            + f'<div>{ico("camera", "ic sm")}Fotos</div><div>{ico("pen", "ic sm")}Notas</div>'
            + f'<div class="go">{svg("check")}Terminé</div></div>')
    + pts(["Solo ve lo suyo: **ruta, kit, pasos y notas.**", "Fotos y horas con un toque. La oficina se entera al momento."]))

# ───────────────────────── 17 · PANEL DEL CLIENTE
add(6, head("Panel 4 de 4", "Panel del cliente:", "su proyecto en un link.")
    + phone('<div class="sh1">Hola, Sra. López</div><div class="sh2">Su baño nuevo</div>'
            '<div class="prog" style="--p:66%"><i></i></div><div class="qrow" style="border:0;padding:0"><span>Día 4 de 6</span><span>66%</span></div>'
            + li("calendar-check", "Inspección final", "Jueves 10:00 AM", "Próximo", "info", "#2F6E89")
            + f'<div class="fotos"><div>{svg("camera")}Antes</div><div>{svg("camera")}Hoy</div><div>{svg("camera")}Detalle</div></div>'
            + li("package", "Materiales usados", "Regadera y llave en negro mate, válvula nueva", None, c="#5B3E8A")
            + li("card", "Su cuenta", "Depósito pagado · resta $4,900", None, c="#2F7A4B")
            + f'<div class="lk">{svg("lock")}<span>Entra con su correo. El link se cierra 30 días después de terminar.</span></div>')
    + pts(["Ve avance, fotos y fechas **sin llamar a la oficina.**",
           "Al terminar recibe el **reporte final por correo** con fotos y garantía, guardado en su carpeta."]))

# ───────────────────────── 18 · CIERRE DEL TRABAJO
pasos = [("check", "Jorge toca “Terminé”", "Desde su celular, con las fotos del después."),
         ("card", "Recibo con link para pagar", "El cliente paga con tarjeta el mismo día."),
         ("mail", "Reporte final por correo", "Fotos, materiales usados y garantía, guardado en su carpeta."),
         ("star", "Reseña en Google", "Un link directo a su perfil, cuando el cliente está contento.")]
add(7, head("Después del trabajo", "Termina el trabajo:", "cobro, reporte y reseña.")
    + '<div class="steps">' + f'<div class="arr">{svg("arrow-down")}</div>'.join(
        f'<div class="sp">{ico(i)}<div><h4>{e(t)}</h4><p>{e(p)}</p></div></div>' for i, t, p in pasos) + "</div>"
    + '<div class="win2">' + "".join(f'<span>{svg("tick")}{e(t)}</span>' for t in ["Cobrado el mismo día", "Cero facturas a mano", "Más reseñas"]) + "</div>")

# ───────────────────────── 19 · MANTENIMIENTO
add(7, head("Después del trabajo", "El cliente", "regresa solo.")
    + phone('<div class="sh1">Texto automático · 12 meses después</div>'
            '<div class="bub a"><small>Plomería de Miguel</small>Hola, Sra. Ramírez. Ya le toca la limpieza anual de su calentador. Tenemos espacio el martes a las 9:00 AM.</div>'
            '<div class="btns"><span class="btn g">Sí, ese día</span><span class="btn l">Otro día</span></div>'
            '<div class="sh1" style="margin-top:6px">Próximas fechas de sus clientes</div>'
            + li("droplet", "Limpieza de calentador", "Cada 12 meses · 38 clientes", "Este mes: 6", "info", "#2F6E89")
            + li("arrow-down", "Limpieza de drenaje", "Cada 6 meses · 21 clientes", "Este mes: 4", "info", "#2F6E89"))
    + pts(["Cada servicio con **su próxima fecha.** El aviso sale solo y la cita cae en la agenda.",
           "Si tu compañía es de mantenimiento: **planes mensuales o anuales,** cada uno con su recordatorio."]))

# ───────────────────────── 20 · LO QUE SE AHORRA
ahorro = [("Contestar y regresar llamadas", 8, 2), ("Agendar y confirmar citas", 4, 1), ("Cotizar y dar seguimiento", 4, 1),
          ("Vueltas a la tienda", 3, 0.5), ("Horas y reportes de las cuadrillas", 3, 0.5), ("Cobrar y perseguir pagos", 3, 1),
          ("Permisos e inspecciones", 2, 0.5)]


def h(x):
    return f"{x:g}".replace(".", ".") + " h"


add(8, head("El resultado", "Lo que se ahorra", "cada semana.")
    + '<div class="bars"><div class="leg"><span><i></i>Hoy</span><span><i class="s"></i>Con el sistema</span></div>'
    + "".join(f'<div class="br"><h5>{e(t)}<span>{h(a)} → {h(b)}</span></h5><div class="bx2"><i class="h" style="--w:{a / 8 * 100:.0f}"></i>'
              f'<i class="s" style="--w:{max(b / 8 * 100, 3):.0f}"></i></div></div>' for t, a, b in ahorro) + "</div>"
    + '<div class="res"><b>≈ 20 h</b><p>a la semana. <strong>Medio empleado de tiempo completo</strong> que regresa al negocio.</p></div>'
    + '<p class="nt">Ejemplo con una plomería de 6 personas. Cada compañía tiene sus propios números.</p>')

# ───────────────────────── 21 · A LA MEDIDA
giros = [("droplet", "Plomería", True), ("house", "Techos", False), ("hard-hat", "Concreto", False), ("sun", "Limpieza exterior", False),
         ("zap", "Electricidad", False), ("wind", "Aire acondicionado", False), ("leaf", "Jardinería", False), ("hammer", "Remodelación", False)]
add(8, head("Para tu compañía", "El mismo sistema,", "a la medida de tu compañía.")
    + '<div class="ind">' + "".join(f'<div{" class=on" if on else ""}>{ico(i)}{e(t)}</div>' for i, t, on in giros) + "</div>"
    + pts(["Se construye **por fases:** empiezas por lo que más te duele.", "En inglés y español, para la oficina, las cuadrillas y tus clientes.",
           "Tu número y tu información **siguen siendo tuyos.**"]))

# ───────────────────────── 22 · CIERRE
add(8, '<div class="cta"><div><div class="ky">Siguiente paso</div><h1 class="h">Escríbeme <span class="kw">SISTEMA</span> por mensaje.</h1>'
       '<p class="ld">Te enseño cómo se vería en tu compañía.</p></div>'
       '<div class="cbox"><div class="adl"><span>ad<b>s</b>ync</span><small>ai marketing agency</small></div>'
       '<div class="who3">José Antonio Torres</div>'
       f'<div class="ci">{svg("phone")}(209) 850-5872</div>'
       '<div class="bars5">' + "".join(f'<i style="--bc:{C[k]}"></i>' for k in (3, 4, 5, 6, 7)) + "</div></div></div>", "cta")

TOTAL = len(H)
ADL = '<div class="adl"><span>ad<b>s</b>ync</span><small>ai marketing agency</small></div>'


def frame(n, cap, body, cls):
    pie = "AdSync AI Agency · Valle Central · Bay Area · Sacramento" if cls == "cta" else "Empresa de ejemplo · Plomería de Miguel"
    bi = ' style="height:100%" data-nofit="1"' if cls == "cta" else ""
    return (f'<section class="st" id="h{n}" style="--c:{C[cap]}"><div class="top"><div class="cap"><i></i>{e(CAP[cap])}</div>'
            f'<div class="num">{n:02d} / {TOTAL:02d}</div></div><div class="mn"><div class="bi"{bi}>{body}</div></div>'
            f'<div class="ft"><span>{e(pie)}</span>{ADL if cls != "cta" else ""}</div></section>')


CSS = (pathlib.Path(__file__).resolve().parent / "historias.css").read_text(encoding="utf-8")
secs = "\n".join(frame(i + 1, cap, body, cls) for i, (cap, body, cls) in enumerate(H))
doc = f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Historias · El sistema de una plomería, por dentro · AdSync</title><style>{CSS}</style></head>
<body>
<div class="stage" id="stage">
{secs}
</div>
<div class="hint">← → para avanzar · clic a los lados</div>
<script>
(function(){{
  var S=[].slice.call(document.querySelectorAll('.st')), i=0, stage=document.getElementById('stage');
  if(location.search.indexOf('all')>=0) document.body.classList.add('all');
  function fit(){{
    S.forEach(function(s){{
      var mn=s.querySelector('.mn'), bi=s.querySelector('.bi'); if(bi.dataset.nofit) return;
      var vis=s.classList.contains('on')||document.body.classList.contains('all');
      if(!vis){{ s.style.display='flex'; }}
      var z=1, over=function(){{ return mn.scrollHeight>mn.clientHeight+1; }};
      while(over() && z>0.8){{ z-=0.02; bi.style.zoom=z.toFixed(2); }}
      while(z<1.22){{ bi.style.zoom=(z+0.02).toFixed(2); if(over()){{ bi.style.zoom=z.toFixed(2); break; }} z+=0.02; }}
      if(!vis){{ s.style.display=''; }}
    }});
    window.__fitted=true;
  }}
  function scale(){{
    if(document.body.classList.contains('all')) return;
    var k=Math.min(innerWidth/1080, innerHeight/1920);
    stage.style.transform='translate(-50%,-50%) scale('+k+')';
    stage.style.transformOrigin='50% 50%';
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
  }});
  addEventListener('click',function(ev){{ if(document.body.classList.contains('all')) return; go(ev.clientX>innerWidth/2?i+1:i-1); }});
  addEventListener('resize',scale);
  var h=parseInt((location.hash||'#1').slice(1),10); go(isNaN(h)?0:h-1); scale();
  (document.fonts?document.fonts.ready:Promise.resolve()).then(fit);
}})();
</script>
</body></html>'''
out.write_text(doc, encoding="utf-8")
print("ok", out, TOTAL, "historias")
