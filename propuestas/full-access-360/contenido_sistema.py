# Contenido del "Sistema por fases" para FULL ACCESS 360 EXTERIOR CLEANING (dueño: Erik) — 8-9 dic 2026, Claude Code.
# Base: sistema de Form & Function (Alberto) y formato del skill propuesta-automatizacion-fases (mismo modelo de bloques).
# v3: el centro es la AGENDA y las fugas de tiempo. Usted + 3 trabajadores (4 cuentas). Servicios mensuales y anuales
#     que se agendan solos, agente de llamadas, seguimiento de llamadas y seguimiento de Gmail. Esquema del sistema.
#     PRECIOS de las fases en blanco ("$ ____"): Tony los escribe a mano. Única cifra impresa: mensualidad $750/mes.
#     Bloques propios de render_hojas.py de esta carpeta: "valor", "resuelve", "gana", "esquema"; nota tono "resuelve".
# Fuente: lo que Tony vio con el dueño (no tiene agenda, se le olvida agendar y a qué cliente le toca servicio mensual
#         o anual, llamadas/mensajes/agendas de cada quien sin control, no tiene tiempo para revisar, necesita escalar;
#         sin website por ahora; trabaja Lodi, Stockton, Galt y ciudades vecinas).
# Los números de la hoja "valor" son un EJEMPLO con números redondos, marcado así; se llenan con los del cliente.
# NUNCA mostrar un total sumado (regla de la agencia). Solo español por ahora.

# v4 (9 dic): Tony decide mostrar precios de lista por fase; él ofrece el descuento en persona.
PRECIOS = {"f1": 3500, "f2": 3000, "f3": 2000, "f4": 1500, "f5": 2000, "mens": 750}

UI = {
    "idioma": "es",
    "archivo_hojas": "SISTEMA-FULL-ACCESS-360-HOJAS-2026-12",
    "archivo_presentacion": "SISTEMA-FULL-ACCESS-360-PRESENTACION-2026-12",
    "titulo_doc": "Sistema Full Access 360 — Propuesta por fases",
    "badge": "Propuesta por fases",
    "pie_izq": "Full Access 360 Exterior Cleaning — Sistema por fases · Diciembre 2026",
    "pie_der": "adsynciaagency@gmail.com",
    "pag": "Pág.",
    "fase_nombre": {0: "El sistema", 1: "Fase 1 · Agenda central", 2: "Fase 2 · Agente y seguimiento de llamadas",
                    3: "Fase 3 · Servicios mensuales y anuales", 4: "Fase 4 · Seguimiento de Gmail y mensajes",
                    5: "Fase 5 · Campo, cobro y reseñas"},
    "fase_corto": {1: "Fase 1", 2: "Fase 2", 3: "Fase 3", 4: "Fase 4", 5: "Fase 5"},
    "o_bien": "o bien",
    "dispara": "Lo que pasa solo",
    "ejemplo": "Ejemplo · datos ficticios",
    "incluye": "Lo que recibe",
    "tiempo": "Listo en",
    "inversion_fase": "Inversión de la fase",
    "pago_unico": "pago único",
    "por_mes": "/mes",
    "si": "Sí, la quiero",
    "no": "Por ahora no",
    "notas_titulo": "Notas de esta fase",
    "nav_ayuda": "← → para avanzar · F pantalla completa",
}

NOTAS_FASE = {"t": "notas", "agregar": "¿Qué le gustaría agregar a esta fase?", "quitar": "¿Qué le gustaría quitar?", "lineas": 4}

PAGINAS = [
# ───────────────────────────── PORTADA
{"id": "portada", "fase": 0, "bloques": [
  {"t": "hero",
   "kicker": "Propuesta de sistema · Diciembre 2026",
   "titulo": "El sistema", "acento": "Full Access 360.",
   "texto": "Una sola agenda para usted y sus trabajadores, donde cada llamada, mensaje y correo queda atendido, y cada cliente con servicio mensual o anual se agenda solo cuando le toca. Usted recupera su tiempo y el negocio puede crecer sin depender de su memoria.",
   "para": "Preparado para **Erik** · **Full Access 360 Exterior Cleaning** · Lodi, Stockton, Galt y ciudades vecinas · Por José Antonio Torres, AdSync AI Agency",
   "chips": [{"texto": "Fase 1 · Agenda central", "fase": 1},
             {"texto": "Fase 2 · Agente y seguimiento de llamadas", "fase": 2},
             {"texto": "Fase 3 · Servicios mensuales y anuales", "fase": 3},
             {"texto": "Fase 4 · Seguimiento de Gmail y mensajes", "fase": 4},
             {"texto": "Fase 5 · Campo, cobro y reseñas", "fase": 5}]},
]},
# ───────────────────────────── DIAGNÓSTICO
{"id": "diagnostico", "fase": 0, "bloques": [
  {"t": "encabezado", "kicker": "Lo que vimos", "titulo": "Un negocio con clientes fijos", "acento": "y poco tiempo.",
   "lead": "Limpieza de paneles solares, lavado de techos y malla contra palomas en Lodi, Stockton, Galt y las ciudades vecinas, con clientes de servicio mensual y anual. El trabajo está; lo que falta es tiempo."},
  {"t": "nota", "tono": "fase", "texto": "**Lo que usted necesita:** una agenda que trabaje por usted. Que le diga a quién le toca servicio, quién de su equipo va, qué llamadas y correos faltan por contestar, sin que usted tenga que estar revisando todo."},
  {"t": "encabezado", "kicker": "Dónde se va el tiempo", "titulo": "Cuatro fugas", "acento": "de tiempo y de dinero.",
   "lead": "Hoy todo pasa por su cabeza y su teléfono. Mientras sea así, el negocio solo crece hasta donde le alcanza el día."},
  {"t": "problemas", "items": [
     {"n": "01", "titulo": "No hay una agenda central", "texto": "Cada quien lleva su agenda a su manera. Para saber qué toca hoy, usted tiene que preguntar, revisar y acordarse."},
     {"n": "02", "titulo": "Servicios fijos que se olvidan", "texto": "Clientes con servicio mensual o anual a los que nadie les agenda a tiempo. Se pasa la fecha, el cliente espera o se va con otro."},
     {"n": "03", "titulo": "Llamadas, textos y correos sin seguimiento", "texto": "Entran por todos lados y nadie sabe cuál ya se contestó. Lo que no se contesta hoy, mañana se olvida."},
     {"n": "04", "titulo": "Todo depende de usted", "texto": "Usted es la agenda, el que contesta y el que se acuerda. No le queda tiempo para crecer."}],
   "fuente": "Lo que nos platicó sobre cómo trabaja hoy."},
]},
# ───────────────────────────── LO QUE ENCONTRAMOS (investigación en internet, 9 dic 2026)
# Fuentes: Google (perfil Full Access 360 Exterior Cleaning), Yelp (Full Access Power Wash / Full Access Solar Wash),
# Facebook (Full Access Solar Wash), Nextdoor, MapQuest. CONFIRMAR CON ERIK que esos perfiles son suyos antes de presentar.
{"id": "encontramos", "fase": 0, "bloques": [
  {"t": "encabezado", "kicker": "Lo que encontramos en internet", "titulo": "Sus clientes lo buscan", "acento": "y lo encuentran con tres nombres.",
   "lead": "Antes de esta reunión buscamos su negocio como lo buscaría un cliente nuevo. Esto es lo que ve."},
  {"t": "tarjetas", "cols": 2, "items": [
     {"icono": "globe", "titulo": "Tres nombres, varios perfiles", "texto": "Full Access Power Wash, Full Access Solar Wash y Full Access 360 Exterior Cleaning, en Google, Yelp, Facebook y Nextdoor, con direcciones y teléfonos que no coinciden."},
     {"icono": "star", "titulo": "Pocas reseñas, repartidas", "texto": "Entre 2 y 6 reseñas por perfil, con calificación distinta en cada uno. Con tan pocas, cada reseña pesa mucho, para bien y para mal."},
     {"icono": "phone", "titulo": "Solo se agenda por teléfono", "texto": "No hay dónde pedir cotización ni apartar fecha. Si nadie contesta porque están arriba de un techo, el cliente sigue buscando."},
     {"icono": "chart", "titulo": "La competencia ya junta reseñas", "texto": "En Stockton hay compañías de limpieza de paneles con más de 20 reseñas de 5 estrellas. El cliente nuevo compara eso primero."}]},
  {"t": "nota", "tono": "resuelve", "texto": "**Lo bueno:** lo que hacen ya tiene clientes contentos; las reseñas hablan de buen trabajo con la malla y de llegar a tiempo. El sistema junta todo en un solo nombre, contesta cada llamada y le pide la reseña a cada cliente."},
]},
# ───────────────────────────── EL VALOR
{"id": "valor", "fase": 0, "bloques": [
  {"t": "encabezado", "kicker": "El valor real", "titulo": "Lo que hoy le cuestan", "acento": "las fugas.",
   "lead": "Tiempo que usted pasa revisando, servicios que se pasan y llamadas que se van con otro. Aquí la cuenta con números redondos, y al lado el espacio para los suyos."},
  {"t": "valor", "titulo": "La cuenta, con números de ejemplo",
   "columnas": ["", "Ejemplo", "Sus números"],
   "filas": [["Horas a la semana revisando agendas, llamadas y correos", "8", ""],
             ["Horas que usted recupera al mes", "32", "", "resultado"],
             ["Servicios mensuales o anuales que se pasan sin agendar, al mes", "4", ""],
             ["Lo que deja un servicio en promedio", "$300", "$"],
             ["Lo que se deja de cobrar cada mes", "$1,200", "$", "resultado"],
             ["Llamadas sin contestar o sin seguimiento, a la semana", "3", ""],
             ["Trabajo que se va con otro cada mes", "$3,600", "$", "resultado"]],
   "pie": "Ejemplo con números redondos para mostrar la cuenta, no un resultado garantizado. Lo llenamos juntos con los números reales de su negocio."},
  {"t": "nota", "tono": "resuelve", "texto": "**La idea es simple:** el sistema no le inventa clientes; hace que no se le escapen los que ya tiene, y le devuelve las horas que hoy se le van en acordarse de todo. Con ese tiempo usted puede crecer."},
]},
# ───────────────────────────── ESQUEMA
{"id": "esquema", "fase": 0, "bloques": [
  {"t": "encabezado", "kicker": "El esquema del sistema", "titulo": "Usted y tres trabajadores,", "acento": "una sola agenda.",
   "lead": "Todo lo que entra llega a la agenda central. De ahí, a cada quien le llega solo lo que le toca."},
  {"t": "esquema",
   "entradas_titulo": "Lo que entra",
   "entradas": [{"icono": "phone-in", "fase": 2, "titulo": "Llamadas", "texto": "Contesta su equipo o el agente de llamadas."},
                {"icono": "message", "fase": 4, "titulo": "Mensajes de texto", "texto": "Todos en un solo lugar."},
                {"icono": "mail", "fase": 4, "titulo": "Gmail", "texto": "Los correos de clientes, con seguimiento."},
                {"icono": "repeat", "fase": 3, "titulo": "Clientes con plan", "texto": "Mensual o anual: el sistema sabe cuándo les toca."}],
   "centro": {"icono": "calendar", "fase": 1, "titulo": "La agenda central",
              "items": ["Quién llamó y qué pidió", "A qué cliente le toca servicio", "Quién va a cada trabajo y cuándo",
                        "Qué falta por contestar", "Qué falta por cobrar"]},
   "salidas_titulo": "A quién le llega",
   "salidas": [{"icono": "user", "fase": 1, "titulo": "Usted", "texto": "Ve todo desde su celular, sin preguntar."},
               {"icono": "users", "fase": 1, "titulo": "Sus 3 trabajadores", "texto": "Cada quien ve su agenda del día."},
               {"icono": "house", "fase": 5, "titulo": "El cliente", "texto": "Confirmaciones, recordatorios y recibos."},
               {"icono": "chart", "fase": 5, "titulo": "Reporte del lunes", "texto": "Cómo le fue a su negocio en la semana."}],
   "pie": "4 cuentas: usted y tres trabajadores. Cada quien entra desde su celular con su propia cuenta."},
  {"t": "recorrido", "titulo": "El camino de un cliente con servicio fijo",
   "pasos": [{"texto": "Llama o escribe", "fase": 2}, {"texto": "Queda en la agenda", "fase": 1}, {"texto": "Se le asigna a un trabajador", "fase": 1},
             {"texto": "Trabajo con fotos", "fase": 5}, {"texto": "Recibo y pago", "fase": 5}, {"texto": "Reseña", "fase": 5},
             {"texto": "Le toca otra vez", "fase": 3}, {"texto": "Se agenda solo", "fase": 3}]},
]},
# ───────────────────────────── PROBLEMA → SOLUCIÓN
{"id": "resuelve", "fase": 0, "bloques": [
  {"t": "encabezado", "kicker": "Cómo se resuelve", "titulo": "Cada fuga,", "acento": "con su fase.",
   "lead": "Cada fase cierra una fuga. Usted empieza por la agenda y suma las demás cuando quiera."},
  {"t": "resuelve", "filas": [
     {"fase": 1, "problema": "No hay una agenda central. Usted tiene que revisar todo.",
      "solucion": "Una sola agenda para usted y sus 3 trabajadores. Cada quien ve su día en el celular.",
      "resultado": "Usted sabe qué toca hoy sin preguntar."},
     {"fase": 2, "problema": "Llamadas que nadie contesta y que nadie regresa.",
      "solucion": "El agente de llamadas contesta y agenda. Cada llamada perdida recibe respuesta y seguimiento.",
      "resultado": "Ninguna llamada se va con otro."},
     {"fase": 3, "problema": "Clientes de servicio mensual o anual que se olvidan.",
      "solucion": "El sistema sabe cuándo le toca a cada cliente, le escribe para confirmar y lo pone en la agenda.",
      "resultado": "Los servicios fijos se agendan solos."},
     {"fase": 4, "problema": "Correos y textos que se quedan sin contestar.",
      "solucion": "Los correos de Gmail y los textos llegan al historial del cliente, con aviso si nadie contesta.",
      "resultado": "Nada se queda sin respuesta."},
     {"fase": 5, "problema": "Cobros que se atrasan y pocas reseñas.",
      "solucion": "Al terminar: fotos, recibo con link para pagar y petición de reseña en Google.",
      "resultado": "Cobra el mismo día y sube en Google."}]},
]},
# ───────────────────────────── FASE 1 · 1 de 3 — la agenda central
{"id": "f1-agenda", "fase": 1, "bloques": [
  {"t": "encabezado", "kicker": "Fase 1 · Agenda central · 1 de 3", "titulo": "Una sola agenda", "acento": "para todo su equipo.",
   "lead": "Usted y sus tres trabajadores, cada quien con su cuenta. Lo que se agenda en un lado lo ven todos los que deben verlo."},
  {"t": "nota", "tono": "resuelve", "texto": "**Resuelve:** no saber qué toca hoy, quién va y a dónde, sin tener que preguntar ni revisar celulares."},
  {"t": "maqueta", "titulo": "La agenda de hoy · jueves",
   "columnas": ["Hora", "Trabajo", "Quién va", "Estado"], "estado_col": 3,
   "filas": [["8:00 AM", "Plan cada 3 meses · 24 paneles · Lodi", "Trabajador 1", "✓ Confirmada"],
             ["10:30 AM", "Lavado de techo (soft wash) · Stockton", "Trabajador 2", "✓ Confirmada"],
             ["1:00 PM", "Malla contra palomas · 18 paneles · Galt", "Trabajador 1", "⏳ Sin confirmar"],
             ["3:30 PM", "Estimado en sitio · techo de 2 pisos · Lodi", "Usted", "✓ Confirmada"]],
   "pie": "Cada trabajador ve solo sus trabajos. Usted ve los de todos."},
  {"t": "tarjetas", "cols": 3, "items": [
     {"icono": "mail", "titulo": "Confirma solo", "texto": "Al cliente le llega su cita con dos botones: Confirmo / Cambiar. Nadie tiene que llamar para confirmar."},
     {"icono": "bell", "titulo": "Recordatorios", "texto": "Un día antes y la mañana del trabajo, al cliente y al trabajador que va."},
     {"icono": "map", "titulo": "Días por zona", "texto": "Días apartados para Lodi, Stockton y Galt, para no cruzar la zona dos veces el mismo día."}]},
]},
# ───────────────────────────── FASE 1 · 2 de 3 — la pantalla del dueño
{"id": "f1-direccion", "fase": 1, "bloques": [
  {"t": "encabezado", "kicker": "Fase 1 · Agenda central · 2 de 3", "titulo": "Su negocio completo,", "acento": "en su celular.",
   "lead": "Sin revisar agendas ni preguntar: lo de hoy, lo de la semana y quién de su equipo hizo qué."},
  {"t": "tarjetas", "cols": 2, "items": [
     {"icono": "calendar", "titulo": "Hoy y la semana", "texto": "Cada trabajo con su estado: agendado, confirmado, terminado o cobrado."},
     {"icono": "users", "titulo": "Agenda por trabajador", "texto": "Qué tiene cada quien hoy y quién tiene espacio para un trabajo más."},
     {"icono": "bell", "titulo": "Avisos al momento", "texto": "Cita nueva, cliente que pidió cambio, trabajo sin confirmar y llamada perdida."},
     {"icono": "message", "titulo": "Todo el historial del cliente", "texto": "Cada llamada, texto, correo y foto, en orden, en una sola pantalla."}]},
  {"t": "flujo", "titulo": "Un cambio de último momento",
   "items": [
     {"icono": "rain", "titulo": "Llueve o un trabajador falta", "texto": "Usted mueve el trabajo en la agenda, o se lo pasa a otro trabajador."},
     {"icono": "mail", "titulo": "Aviso al cliente", "texto": "Le llega el cambio y elige otra fecha con un toque."},
     {"icono": "users", "titulo": "Aviso al trabajador", "texto": "Su agenda se actualiza sola. Nadie tiene que llamar a nadie."}]},
  {"t": "nota", "tono": "resuelve", "texto": "**Lo que usted gana:** deja de ser la agenda del negocio. Puede estar en campo, de viaje o con su familia y saber qué está pasando."},
]},
# ───────────────────────────── FASE 1 · 3 de 3 — cierre
{"id": "f1-cierre", "fase": 1, "bloques": [
  {"t": "encabezado", "kicker": "Fase 1 · Agenda central · 3 de 3", "titulo": "Fase 1,", "acento": "lo que usted recibe.",
   "lead": "Es la base de todo: las demás fases llenan esta misma agenda."},
  {"t": "gana", "items": ["Sabe qué toca hoy y quién va, sin preguntar",
                          "Sus trabajadores ven su día solos en el celular",
                          "Los clientes confirman sin que nadie llame"]},
  {"t": "cierre", "fase": 1, "precio_clave": "f1", "pagos": "50% al iniciar · 50% al terminar",
   "tiempo": "2 a 3 semanas.",
   "incluye": ["Agenda central para usted y 3 trabajadores (4 cuentas)",
               "La agenda de cada trabajador en su celular",
               "Su pantalla con el día, la semana y quién hizo qué",
               "Confirmación Confirmo / Cambiar y recordatorios",
               "Días por zona y cambios por lluvia",
               "Historial completo de cada cliente",
               "Capacitación a usted y a su equipo"]},
  NOTAS_FASE,
]},
# ───────────────────────────── FASE 2 · 1 de 3 — agente de llamadas
{"id": "f2-agente", "fase": 2, "bloques": [
  {"t": "encabezado", "kicker": "Fase 2 · Agente y seguimiento de llamadas · 1 de 3", "titulo": "Su teléfono", "acento": "siempre contesta.",
   "lead": "Su mismo número. Si usted o su equipo no pueden contestar, contesta el agente de llamadas y deja la cita en la agenda."},
  {"t": "nota", "tono": "resuelve", "texto": "**Resuelve:** llamadas que no se contestan porque están en campo con la máquina prendida, de noche o en fin de semana."},
  {"t": "flujo", "titulo": "Qué pasa cuando alguien llama",
   "items": [
     {"icono": "phone-in", "titulo": "El cliente llama", "texto": "A su número de siempre: el de Google y el de sus camionetas."},
     {"icono": "mic", "titulo": "Aviso de grabación", "texto": "Un mensaje corto, en inglés y español, avisa que la llamada se graba, como pide la ley de California."},
     {"icono": "users", "titulo": "Contesta su equipo", "texto": "Suena en el celular de quien le toca.",
      "alt": {"icono": "bot", "titulo": "Agente de llamadas", "texto": "Si nadie contesta, de día, de noche o en fin de semana."}},
     {"icono": "calendar-plus", "titulo": "Queda agendado", "texto": "El agente toma nombre, dirección y servicio, y aparta la cita en la agenda."},
     {"icono": "doc", "titulo": "Queda por escrito", "texto": "Cada llamada se guarda grabada y escrita, con un resumen de dos líneas."}],
   "pie": "Minutos después de colgar, ya está en su celular y en la agenda."},
  {"t": "tarjetas", "cols": 3, "items": [
     {"icono": "bot", "titulo": "Cómo habla el agente", "texto": "Dice que es un asistente automático, en inglés o español. Agenda y toma recados. No da precios."},
     {"icono": "bell", "titulo": "Cliente nuevo, listo para cotizar", "texto": "El agente pregunta cuántos paneles son, de cuántos pisos es la casa y pide una foto por texto. A usted le llega todo junto."},
     {"icono": "swap", "titulo": "Su número sigue siendo suyo", "texto": "Se pasa al sistema con una autorización firmada por usted. Si algún día se va, se lo lleva."}]},
]},
# ───────────────────────────── FASE 2 · 2 de 3 — seguimiento de llamadas
{"id": "f2-seguimiento", "fase": 2, "bloques": [
  {"t": "encabezado", "kicker": "Fase 2 · Agente y seguimiento de llamadas · 2 de 3", "titulo": "Ninguna llamada", "acento": "se queda sin seguimiento.",
   "lead": "Usted sabe quién contestó cada llamada y en qué quedó. Lo que falta, el sistema se lo recuerda a quien le toca."},
  {"t": "ramas",
   "origen": {"icono": "phone", "titulo": "Termina la llamada", "texto": "Ya aparece en el celular con el resumen y el nombre de quien contestó. Solo se marca en qué quedó:"},
   "opciones": [
     {"etiqueta": "AGENDÓ", "clave": "agendo", "icono": "calendar-check",
      "dispara": ["La cita cae en la agenda", "Al cliente le llega su confirmación", "A usted le llega el aviso"]},
     {"etiqueta": "COTIZÓ", "clave": "cotizo", "icono": "doc",
      "dispara": ["Sale la cotización", "Seguimiento solo a los 2, 5 y 10 días", "Usted ve cuánto hay cotizado"]},
     {"etiqueta": "SEGUIMIENTO", "clave": "seguimiento", "icono": "clock",
      "dispara": ["Se pone la fecha para volver a llamar", "Ese día se le recuerda a quien le toca", "Si nadie llama, le avisa a usted"]},
     {"etiqueta": "NO LE INTERESA", "clave": "no", "icono": "x",
      "dispara": ["Se guarda con el motivo", "No le vuelven a llegar mensajes", "Cuenta en el reporte del lunes"]}]},
  {"t": "tarjetas", "cols": 2, "items": [
     {"icono": "phone", "titulo": "Llamada perdida, respuesta al momento", "texto": "Si una llamada no se contesta, al cliente le llega un texto: lo vimos, le regresamos la llamada. Y queda en la lista de pendientes."},
     {"icono": "clipboard", "titulo": "Lista de llamadas por regresar", "texto": "Cada llamada pendiente con su responsable y su fecha. Si se pasa, le llega el aviso a usted."}]},
]},
# ───────────────────────────── FASE 2 · 3 de 3 — cierre
{"id": "f2-cierre", "fase": 2, "bloques": [
  {"t": "encabezado", "kicker": "Fase 2 · Agente y seguimiento de llamadas · 3 de 3", "titulo": "Fase 2,", "acento": "lo que usted recibe.",
   "lead": "Las llamadas llenan la agenda de la Fase 1, sin que nadie tenga que pasarlas a mano."},
  {"t": "gana", "items": ["Ninguna llamada se queda sin respuesta",
                          "Sabe quién contestó y qué se le prometió al cliente",
                          "Cada llamada pendiente tiene responsable y fecha"]},
  {"t": "cierre", "fase": 2, "precio_clave": "f2", "pagos": "50% al iniciar · 50% al terminar",
   "tiempo": "3 a 4 semanas. Pasar el número y aprobar los textos toma de 2 a 4.",
   "incluye": ["Agente de llamadas que contesta y agenda, en inglés y español",
               "Cada llamada grabada, escrita y con resumen",
               "Quién contestó cada llamada y en qué quedó",
               "Texto automático cuando una llamada no se contesta",
               "Lista de llamadas por regresar, con aviso a usted",
               "Cotización con seguimiento a los 2, 5 y 10 días",
               "El agente pide lo necesario para cotizar: paneles, pisos y foto"]},
  NOTAS_FASE,
]},
# ───────────────────────────── FASE 3 · 1 de 2 — servicios mensuales y anuales
{"id": "f3-planes", "fase": 3, "bloques": [
  {"t": "encabezado", "kicker": "Fase 3 · Servicios mensuales y anuales · 1 de 2", "titulo": "Los servicios fijos", "acento": "se agendan solos.",
   "lead": "Cada cliente con plan se registra una vez. El sistema sabe cuándo le toca, le escribe para confirmar y lo pone en la agenda."},
  {"t": "nota", "tono": "resuelve", "texto": "**Resuelve:** clientes de servicio mensual o anual a los que se les pasa la fecha porque nadie se acordó."},
  {"t": "flujo", "titulo": "Un cliente con plan, cada vez que le toca",
   "items": [
     {"icono": "repeat", "titulo": "Se registra el plan", "texto": "Mensual, cada 3 meses, cada 6 o anual, con su servicio y su precio."},
     {"icono": "bell", "titulo": "Le toca otra vez", "texto": "Días antes de la fecha, al cliente le llega su recordatorio con la fecha propuesta."},
     {"icono": "check", "titulo": "Confirma con un toque", "texto": "O pide otro día. Si no contesta, se le vuelve a escribir y a usted le llega el aviso."},
     {"icono": "calendar-plus", "titulo": "Cae en la agenda", "texto": "Se le asigna al trabajador de esa zona. Nadie lo tuvo que agendar a mano."}]},
  {"t": "maqueta", "titulo": "Servicios fijos que tocan este mes",
   "columnas": ["Cliente", "Plan", "Le toca", "Estado"], "estado_col": 3,
   "filas": [["Bodega agrícola · Galt", "Cada 3 meses · 120 paneles", "mar 3", "✓ Confirmada"],
             ["Sra. Martínez · Lodi", "Cada 6 meses · 24 paneles", "jue 12", "✓ Confirmada"],
             ["Sr. Johnson · Stockton", "Anual · lavado de techo", "lun 16", "⏳ Sin confirmar"]],
   "pie": "Usted ve de un vistazo a quién le toca, quién ya confirmó y quién falta."},
]},
# ───────────────────────────── FASE 3 · 2 de 2 — cierre
{"id": "f3-cierre", "fase": 3, "bloques": [
  {"t": "encabezado", "kicker": "Fase 3 · Servicios mensuales y anuales · 2 de 2", "titulo": "Fase 3,", "acento": "lo que usted recibe.",
   "lead": "Sus clientes fijos son su ingreso más seguro. Aquí ninguno se queda sin su servicio."},
  {"t": "gana", "items": ["Ningún servicio fijo se pasa de fecha",
                          "Ingreso de cada mes más seguro",
                          "Usted ya no tiene que acordarse de a quién le toca"]},
  {"t": "cierre", "fase": 3, "precio_clave": "f3", "pagos": "50% al iniciar · 50% al terminar",
   "tiempo": "2 a 3 semanas, después de la Fase 1.",
   "incluye": ["Registro de cada cliente con su plan: mensual, cada 3, 6 o 12 meses",
               "Recordatorio al cliente antes de su fecha, para confirmar",
               "Segundo mensaje y aviso a usted si no confirma",
               "La cita cae sola en la agenda del trabajador de la zona",
               "Lista de servicios fijos del mes, con su estado",
               "Carga de sus clientes fijos actuales al sistema"]},
  NOTAS_FASE,
]},
# ───────────────────────────── FASE 4 · 1 de 2 — Gmail y mensajes
{"id": "f4-gmail", "fase": 4, "bloques": [
  {"t": "encabezado", "kicker": "Fase 4 · Seguimiento de Gmail y mensajes · 1 de 2", "titulo": "Correos y textos,", "acento": "todos con respuesta.",
   "lead": "Los correos de clientes en su Gmail y los textos llegan al historial de cada cliente. Si nadie contesta, el sistema avisa."},
  {"t": "nota", "tono": "resuelve", "texto": "**Resuelve:** correos y mensajes que se quedan sin contestar porque nadie sabía que habían llegado."},
  {"t": "flujo", "titulo": "Un correo de un cliente",
   "items": [
     {"icono": "mail", "titulo": "Llega a su Gmail", "texto": "Como siempre. Usted sigue usando su correo igual."},
     {"icono": "doc", "titulo": "Resumen en dos líneas", "texto": "El sistema lo lee, lo resume y lo guarda en el historial de ese cliente."},
     {"icono": "user", "titulo": "Se le asigna a alguien", "texto": "A usted o a quien le toca contestar, con la fecha para responder."},
     {"icono": "bell", "titulo": "Aviso si nadie contesta", "texto": "Si pasa el tiempo que usted decida sin respuesta, le llega el aviso."}]},
  {"t": "tarjetas", "cols": 3, "items": [
     {"icono": "message", "titulo": "Una sola bandeja", "texto": "Llamadas, textos y correos de cada cliente, en orden, en una sola pantalla."},
     {"icono": "doc", "titulo": "Cotizaciones por correo", "texto": "Las cotizaciones que salen por correo también llevan seguimiento a los 2, 5 y 10 días."},
     {"icono": "shield", "titulo": "Sin dar su contraseña", "texto": "Usted da el permiso desde su propia cuenta de Google y lo puede quitar cuando quiera. Nunca nos da su contraseña."}]},
]},
# ───────────────────────────── FASE 4 · 2 de 2 — cierre
{"id": "f4-cierre", "fase": 4, "bloques": [
  {"t": "encabezado", "kicker": "Fase 4 · Seguimiento de Gmail y mensajes · 2 de 2", "titulo": "Fase 4,", "acento": "lo que usted recibe.",
   "lead": "Todo lo que el cliente le escribe queda junto a sus llamadas y su agenda."},
  {"t": "gana", "items": ["Ningún correo ni texto se queda sin respuesta",
                          "Todo lo de cada cliente en una sola pantalla",
                          "Usted sabe qué falta por contestar sin abrir el correo"]},
  {"t": "cierre", "fase": 4, "precio_clave": "f4", "pagos": "50% al iniciar · 50% al terminar",
   "tiempo": "2 a 3 semanas, después de la Fase 1.",
   "incluye": ["Conexión con su Gmail con su permiso, sin contraseñas",
               "Resumen de cada correo de cliente en su historial",
               "Responsable y fecha para contestar cada correo",
               "Aviso cuando un correo o texto lleva tiempo sin respuesta",
               "Una sola bandeja con llamadas, textos y correos",
               "Seguimiento de cotizaciones enviadas por correo"]},
  NOTAS_FASE,
]},
# ───────────────────────────── FASE 5 · 1 de 2 — campo, cobro y reseñas
{"id": "f5-campo", "fase": 5, "bloques": [
  {"t": "encabezado", "kicker": "Fase 5 · Campo, cobro y reseñas · 1 de 2", "titulo": "Trabajo terminado,", "acento": "cobrado y con reseña.",
   "lead": "Su trabajador marca el trabajo como terminado desde el celular. Lo demás sale solo."},
  {"t": "nota", "tono": "resuelve", "texto": "**Resuelve:** cobros que se atrasan, recibos a mano que se pierden, pocas reseñas en Google y no tener pruebas si un cliente reclama."},
  {"t": "flujo", "titulo": "Del trabajo al pago y a la reseña",
   "items": [
     {"icono": "map-pin", "titulo": "Vamos en camino", "texto": "Con un toque, al cliente le llega el aviso de que ya van para allá."},
     {"icono": "camera", "titulo": "Antes y después", "texto": "Fotos con fecha en el trabajo correcto. Si ven nidos o palomas bajo los paneles, queda anotado para ofrecer la malla."},
     {"icono": "file-plus", "titulo": "Recibo con link para pagar", "texto": "Con su logo y el monto. El cliente paga con tarjeta desde su celular."},
     {"icono": "star", "titulo": "Reseña en Google", "texto": "Un agradecimiento con el link directo para dejar su reseña."}]},
  {"t": "tarjetas", "cols": 3, "items": [
     {"icono": "shield", "titulo": "Fotos que lo protegen", "texto": "Si un cliente dice que algo no se limpió o se dañó, las fotos con fecha lo muestran."},
     {"icono": "chart", "titulo": "Reporte cada lunes", "texto": "Trabajos, cobrado y pendiente, llamadas, servicios fijos y quién de su equipo hizo qué."},
     {"icono": "star", "titulo": "Reseñas sin riesgo", "texto": "Se le pide a todos los clientes, sin regalar nada a cambio, como pide Google."}]},
]},
# ───────────────────────────── FASE 5 · 2 de 2 — cierre
{"id": "f5-cierre", "fase": 5, "bloques": [
  {"t": "encabezado", "kicker": "Fase 5 · Campo, cobro y reseñas · 2 de 2", "titulo": "Fase 5,", "acento": "lo que usted recibe.",
   "lead": "Cierra el círculo: cada trabajo termina cobrado, con fotos y con reseña."},
  {"t": "gana", "items": ["Cobra el mismo día que termina el trabajo",
                          "Más reseñas y más arriba en Google",
                          "Cada lunes sabe cómo le fue a su negocio"]},
  {"t": "cierre", "fase": 5, "precio_clave": "f5", "pagos": "50% al iniciar · 50% al terminar",
   "tiempo": "2 a 3 semanas, después de la Fase 1.",
   "incluye": ["Aviso \"vamos en camino\" al cliente",
               "Fotos de antes y después guardadas por trabajo",
               "Aviso de nidos o palomas para ofrecer la malla protectora",
               "Recibo automático con link para pagar (Square o Stripe)",
               "Recordatorio de cobro y aviso de pago",
               "Petición de reseña en Google al terminar",
               "Reporte de cada lunes"]},
  NOTAS_FASE,
]},
# ───────────────────────────── INVERSIÓN
{"id": "inversion", "fase": 0, "bloques": [
  {"t": "encabezado", "kicker": "Inversión", "titulo": "Usted elige,", "acento": "fase por fase.",
   "lead": "Cada fase se contrata aparte, con contrato firmado: 50% al iniciar y 50% al terminar. Se empieza por la agenda y las demás se deciden después."},
  {"t": "inversion",
   "filas": [{"fase": 1, "titulo": "Fase 1 · Agenda central", "desc": "Una sola agenda para usted y 3 trabajadores, confirmaciones y recordatorios.", "precio_clave": "f1"},
             {"fase": 2, "titulo": "Fase 2 · Agente y seguimiento de llamadas", "desc": "Agente que contesta y agenda, llamadas por escrito y seguimiento de cada llamada.", "precio_clave": "f2"},
             {"fase": 3, "titulo": "Fase 3 · Servicios mensuales y anuales", "desc": "Cada cliente con plan se agenda solo cuando le toca.", "precio_clave": "f3"},
             {"fase": 4, "titulo": "Fase 4 · Seguimiento de Gmail y mensajes", "desc": "Correos y textos con responsable, aviso y una sola bandeja.", "precio_clave": "f4"},
             {"fase": 5, "titulo": "Fase 5 · Campo, cobro y reseñas", "desc": "Fotos, recibo con link para pagar, reseñas y reporte del lunes.", "precio_clave": "f5"}],
   "mensual": [{"titulo": "Mensualidad", "desc": "Agente de llamadas, llamadas grabadas y escritas, agenda, avisos, reportes, soporte y una mejora chica al mes.", "precio_clave": "mens"}],
   "notas": ["La mensualidad no sube cuando agrega más fases.",
             "Incluye un volumen normal de llamadas, minutos del agente y mensajes. Se revisa con usted al primer mes; si sube mucho, lo extra se cobra al costo, sin ganancia.",
             "Su número y su información son suyos. Si un día se va, se lleva el número y una copia de sus datos.",
             "Todo trabajo inicia con contrato firmado."]},
]},
# ───────────────────────────── MEJORAS + CONTACTO
{"id": "mejoras", "fase": 0, "bloques": [
  {"t": "encabezado", "kicker": "Su lista de mejoras", "titulo": "Lo que podemos", "acento": "sumar después.",
   "lead": "Cada mes incluye una mejora chica. Aquí van algunas ideas; anote las suyas y las vamos sumando."},
  {"t": "mejoras", "lineas": 6, "ideas": [
     {"icono": "repeat", "titulo": "Cobro automático del plan", "texto": "Los clientes con plan mensual o anual pagan solos en cada servicio, con su tarjeta guardada."},
     {"icono": "handshake", "titulo": "Cuentas de negocios", "texto": "Locales y oficinas con reporte de fotos para el dueño del negocio después de cada servicio."},
     {"icono": "globe", "titulo": "Página para pedir cotización", "texto": "Cuando usted decida tener website, las cotizaciones entran directo a esta misma agenda."},
     {"icono": "rain", "titulo": "Avisos por temporada", "texto": "Antes de las lluvias o del polen, aviso a clientes anteriores para agendar a tiempo."}]},
  {"t": "contacto", "titulo": "Cualquier duda, aquí estamos.", "sub": "Tony maneja cada cuenta directamente.",
   "nombre": "José Antonio Torres", "tel": "(209) 850-5872", "correo": "adsynciaagency@gmail.com"},
]},
# ───────────────────────────── PREGUNTAS Y NOTAS (van al final; sin precios)
{"id": "reunion-preguntas-1", "fase": 0, "bloques": [
  {"t": "encabezado", "kicker": "Para su presupuesto final · 1 de 2", "titulo": "Unas preguntas", "acento": "para su equipo.",
   "lead": "Con sus respuestas ajustamos el sistema a la medida de su compañía. En cada fase marque si la necesita."},
  {"t": "preguntas", "decide": "¿La necesita?", "opciones": ["Sí", "No", "Tal vez"], "grupos": [
     {"fase": 1, "decide": True, "preguntas": [
        "¿Quiénes son sus 3 trabajadores y en qué zona trabaja cada uno?",
        "¿Cómo lleva la agenda hoy: libreta, calendario del celular o app?",
        "¿Cuántos trabajos hacen en un día normal?"]},
     {"fase": 2, "decide": True, "preguntas": [
        "¿Cuántas llamadas entran en un día normal, y en temporada alta?",
        "Su número principal: ¿es fijo o celular, y a nombre de quién está?",
        "¿Quién contesta las llamadas hoy?"]},
     {"fase": 3, "decide": True, "preguntas": [
        "¿Cuántos clientes tiene con servicio mensual y cuántos con anual?",
        "¿Dónde tiene hoy la lista de esos clientes y sus fechas?",
        "¿Cuántos días antes quiere que se le avise al cliente?"]}]},
]},
{"id": "reunion-preguntas-2", "fase": 0, "bloques": [
  {"t": "encabezado", "kicker": "Para su presupuesto final · 2 de 2", "titulo": "Correos, cobros", "acento": "y programas.",
   "lead": "Lo que nos ayuda a conectar su sistema con lo que ya usa."},
  {"t": "preguntas", "decide": "¿La necesita?", "opciones": ["Sí", "No", "Tal vez"], "grupos": [
     {"fase": 4, "decide": True, "preguntas": [
        "¿Qué correo usa el negocio: Gmail normal o de Google Workspace?",
        "¿Cuántos correos de clientes le llegan en una semana?",
        "¿Usan WhatsApp Business o WhatsApp normal?"]},
     {"fase": 5, "decide": True, "preguntas": [
        "¿Cómo cobra hoy: efectivo, Zelle, tarjeta o cheque?",
        "¿Tiene cuenta de Square o Stripe?",
        "¿Ya tiene perfil de Google Business? ¿Quién lo maneja?"]},
     {"fase": 0, "titulo": "Su contacto", "icono": "user", "preguntas": [
        "¿Quién será el contacto para armar el sistema?",
        "¿Con qué programa factura o lleva la contabilidad?"]}]},
]},
{"id": "reunion-notas", "fase": 0, "bloques": [
  {"t": "encabezado", "kicker": "Notas de su equipo", "titulo": "Lo que su equipo", "acento": "quiere sumar.",
   "lead": "Anote aquí lo que quieran agregar, quitar o cambiar en cualquier fase. Es su sistema: se arma a la medida de cómo trabajan."},
  {"t": "libreta", "lineas": 9,
   "pie": "Cuando nos regrese estas hojas con sus notas, le mandamos el presupuesto final.",
   "columnas": [{"signo": "+", "titulo": "Agregar"}, {"signo": "−", "titulo": "Quitar"}, {"icono": "pen", "titulo": "Cambiar"}]},
]},
]


def precio(clave):
    """Precio con formato; si la fase no lleva precio impreso (None), devuelve "$" para llenarlo a mano."""
    v = PRECIOS[clave]
    return "$" if v is None else f"${v:,}"


# Las hojas de preguntas y notas (id "reunion*") van al final, después del contacto.
INCLUIR_NOTAS_REUNION = True


def _filtrar(paginas):
    return paginas if INCLUIR_NOTAS_REUNION else [p for p in paginas if not p["id"].startswith("reunion")]


def cargar(idioma="es"):
    """Devuelve (UI, PAGINAS). Por ahora solo español (no hay contenido_en.py)."""
    if idioma == "es":
        return UI, _filtrar(PAGINAS)
    import importlib, sys, pathlib
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    en = importlib.import_module("contenido_en")
    return en.UI, _filtrar(en.PAGINAS)
