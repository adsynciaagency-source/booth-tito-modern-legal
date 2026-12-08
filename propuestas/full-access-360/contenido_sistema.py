# Contenido del "Sistema por fases" para FULL ACCESS 360 EXTERIOR CLEANING — 8 dic 2026, Claude Code.
# Base: sistema de Form & Function (Alberto) y formato del skill propuesta-automatizacion-fases (mismo modelo de bloques).
# v2: lenguaje simple y enfocado en el valor: cada fase dice qué problema resuelve y qué gana el dueño.
#     Bloques nuevos (solo en render_hojas.py de esta carpeta): "valor", "resuelve", "gana"; nota con tono "resuelve".
# Fuente: lo que el dueño le contó a Tony (quiere control de quién toma cada llamada, sistema para 4 personas,
#         sin website por ahora; trabaja Lodi, Stockton, Galt y ciudades vecinas) + ajuste de automatizaciones a
#         limpieza exterior (aviso de cliente nuevo, recibos, recordatorio de limpieza recurrente, reseña en Google).
# Los números de la hoja "valor" son un EJEMPLO con números redondos, marcado así; se llenan con los del cliente.
# Precios como variables. NUNCA mostrar un total sumado (regla de la agencia). Solo español por ahora.

PRECIOS = {"f1": 4000, "f2": 2000, "f3": 2500, "f4": 1500, "mens_ia": 750, "mens_sin": 550}

UI = {
    "idioma": "es",
    "archivo_hojas": "SISTEMA-FULL-ACCESS-360-HOJAS-2026-12",
    "archivo_presentacion": "SISTEMA-FULL-ACCESS-360-PRESENTACION-2026-12",
    "titulo_doc": "Sistema Full Access 360 — Propuesta por fases",
    "badge": "Propuesta por fases",
    "pie_izq": "Full Access 360 Exterior Cleaning — Sistema por fases · Diciembre 2026",
    "pie_der": "adsynciaagency@gmail.com",
    "pag": "Pág.",
    "fase_nombre": {0: "El sistema", 1: "Fase 1 · Control de llamadas", 2: "Fase 2 · Cotizaciones y cobro",
                    3: "Fase 3 · Equipo en campo", 4: "Fase 4 · Clientes que regresan"},
    "fase_corto": {1: "Fase 1", 2: "Fase 2", 3: "Fase 3", 4: "Fase 4"},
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
   "texto": "Para que ninguna llamada se pierda, usted sepa quién contestó y qué se le prometió a cada cliente, cada cotización tenga seguimiento y sus clientes regresen solos cada temporada. Se arma por fases: usted decide cuál y cuándo.",
   "para": "Preparado para **Full Access 360 Exterior Cleaning** · Lodi, Stockton, Galt y ciudades vecinas · Por José Antonio Torres, AdSync AI Agency",
   "chips": [{"texto": "Fase 1 · Control de llamadas", "fase": 1},
             {"texto": "Fase 2 · Cotizaciones y cobro", "fase": 2},
             {"texto": "Fase 3 · Equipo en campo", "fase": 3},
             {"texto": "Fase 4 · Clientes que regresan", "fase": 4}]},
]},
# ───────────────────────────── DIAGNÓSTICO
{"id": "diagnostico", "fase": 0, "bloques": [
  {"t": "encabezado", "kicker": "Lo que nos contó", "titulo": "Un equipo que ya trabaja", "acento": "en toda la zona.",
   "lead": "Limpieza exterior en Lodi, Stockton, Galt y las ciudades vecinas, con un equipo de cuatro personas."},
  {"t": "nota", "tono": "fase", "texto": "**Lo que usted pidió:** tener el control de quién toma cada llamada, qué se le dijo al cliente y en qué quedó. Eso es la Fase 1. Lo demás se suma cuando usted decida."},
  {"t": "encabezado", "kicker": "Dónde se está yendo el dinero", "titulo": "Cuatro fugas", "acento": "que hoy le cuestan trabajos.",
   "lead": "No es falta de clientes. Es que cada llamada, cotización y recordatorio depende del teléfono y la memoria de alguien."},
  {"t": "problemas", "items": [
     {"n": "01", "titulo": "No sabe quién contestó ni qué se prometió", "texto": "No queda escrito quién tomó la llamada, qué pidió el cliente ni qué precio se le dio. Cuando el cliente vuelve a llamar, nadie sabe en qué quedó."},
     {"n": "02", "titulo": "Llamadas que se van con otro", "texto": "Con la máquina prendida en campo no se oye el teléfono. El cliente que no encuentra respuesta le marca al siguiente de la lista."},
     {"n": "03", "titulo": "Cotizaciones que se enfrían", "texto": "Se manda el precio y, si el cliente no contesta, nadie le vuelve a escribir. Ese trabajo ya estaba casi ganado."},
     {"n": "04", "titulo": "Clientes que no regresan", "texto": "La limpieza exterior se repite cada 6 o 12 meses. Si nadie le recuerda al cliente, cuando le toca otra vez ya no se acuerda de quién se la hizo."}],
   "fuente": "Lo que nos platicó sobre cómo trabaja hoy y lo que vemos en otros negocios de servicio en campo."},
]},
# ───────────────────────────── EL VALOR
{"id": "valor", "fase": 0, "bloques": [
  {"t": "encabezado", "kicker": "El valor real", "titulo": "Lo que vale", "acento": "una llamada perdida.",
   "lead": "Cada llamada sin contestar es un trabajo que se lleva otra compañía. Aquí está la cuenta con números redondos, y al lado el espacio para poner los suyos."},
  {"t": "valor", "titulo": "La cuenta, con números de ejemplo",
   "columnas": ["", "Ejemplo", "Sus números"],
   "filas": [["Llamadas que no se contestan a la semana", "3", ""],
             ["Lo que deja un trabajo en promedio", "$300", "$"],
             ["Trabajo que se va con otro cada mes", "$3,600", "$", "resultado"],
             ["Cotizaciones sin respuesta al mes", "6", ""],
             ["Si con seguimiento se cierra 1 de cada 3, al mes", "$600", "$", "resultado"],
             ["Clientes del año pasado que no volvieron a llamar", "40", ""],
             ["Si 1 de cada 4 regresa con un recordatorio, en el año", "$3,000", "$", "resultado"]],
   "pie": "Ejemplo con números redondos para mostrar la cuenta, no un resultado garantizado. Lo llenamos juntos con los números reales de su negocio."},
  {"t": "nota", "tono": "resuelve", "texto": "**La idea es simple:** el sistema no le trae clientes nuevos; hace que no se le escapen los que ya le están llamando, y que los que ya atendió regresen. Por eso se paga con los trabajos que hoy se pierden."},
]},
# ───────────────────────────── PROBLEMA → SOLUCIÓN
{"id": "resuelve", "fase": 0, "bloques": [
  {"t": "encabezado", "kicker": "Cómo se resuelve", "titulo": "Cada fuga,", "acento": "con su fase.",
   "lead": "Cada fase cierra una de las fugas. Usted empieza por la que más le duele y suma las demás cuando quiera."},
  {"t": "resuelve", "filas": [
     {"fase": 1, "problema": "No sabe quién contestó ni qué se prometió. Llamadas que se van con otro.",
      "solucion": "Cada llamada queda grabada, escrita y con el nombre de quien contestó. Si nadie contesta, contesta un asistente.",
      "resultado": "Usted tiene el control desde su celular y ningún cliente se queda sin respuesta."},
     {"fase": 2, "problema": "Cotizaciones que se enfrían. Cobros que se atrasan.",
      "solucion": "La cotización sale con su logo y el sistema le da seguimiento solo. Al terminar, el recibo sale con link para pagar.",
      "resultado": "Más cotizaciones cerradas y el dinero entra el mismo día."},
     {"fase": 3, "problema": "Su equipo le llama para saber a dónde ir. Sin pruebas si un cliente reclama.",
      "solucion": "Cada quien ve su ruta en el celular y toma fotos de antes y después.",
      "resultado": "Menos llamadas para usted y fotos que lo protegen y le sirven de publicidad."},
     {"fase": 4, "problema": "Clientes que no regresan. Pocas reseñas en Google.",
      "solucion": "Al terminar se pide la reseña y, a los 6 o 12 meses, el cliente recibe su recordatorio.",
      "resultado": "Trabajo repetido sin salir a buscarlo y más arriba en Google."}]},
]},
# ───────────────────────────── MAPA DEL SISTEMA
{"id": "mapa", "fase": 0, "bloques": [
  {"t": "encabezado", "kicker": "Cómo funciona todo junto", "titulo": "Cuatro personas,", "acento": "un solo sistema.",
   "lead": "Cada quien ve solo lo que le toca en su celular. Lo que hace uno le llega solo al que sigue."},
  {"t": "roles",
   "centro": {"icono": "monitor", "titulo": "El sistema", "texto": "Guarda cada llamada, cotización, foto, recibo y reseña en un solo lugar. Nada se pierde en un celular."},
   "roles": [
     {"icono": "user", "titulo": "Usted", "sub": "el dueño", "texto": "Ve todo: quién contestó cada llamada, qué se cotizó, los trabajos de hoy y qué ya se cobró."},
     {"icono": "users", "titulo": "Quien contesta", "sub": "cada quien con su cuenta", "texto": "Ve sus llamadas ya resumidas, marca en qué quedó y agenda. Los recordatorios salen solos."},
     {"icono": "wrench", "titulo": "El equipo en campo", "sub": "desde el celular", "texto": "Ve su ruta del día, toma fotos de antes y después y marca \"terminado\"."},
     {"icono": "house", "titulo": "El cliente", "sub": "sin descargar nada", "texto": "Confirma su cita con un toque, recibe su recibo y su recordatorio cuando le toca otra vez."}]},
  {"t": "recorrido", "titulo": "El camino de un cliente, de la primera llamada a la siguiente limpieza",
   "pasos": [{"texto": "Llama", "fase": 1}, {"texto": "Se agenda", "fase": 1}, {"texto": "Confirma", "fase": 1},
             {"texto": "Cotización", "fase": 2}, {"texto": "Seguimiento", "fase": 2}, {"texto": "Trabajo con fotos", "fase": 3},
             {"texto": "Recibo y pago", "fase": 2}, {"texto": "Reseña", "fase": 4}, {"texto": "Siguiente limpieza", "fase": 4}]},
]},
# ───────────────────────────── FASE 1 · 1 de 5 — las llamadas
{"id": "f1-llamadas", "fase": 1, "bloques": [
  {"t": "encabezado", "kicker": "Fase 1 · Control de llamadas · 1 de 5", "titulo": "Ninguna llamada", "acento": "se pierde.",
   "lead": "Su mismo número de siempre. Cada llamada queda grabada y escrita. Si nadie contesta, contesta un asistente."},
  {"t": "nota", "tono": "resuelve", "texto": "**Resuelve:** llamadas que se van con otro porque nadie pudo contestar, y no saber qué se habló."},
  {"t": "flujo", "titulo": "Qué pasa cuando alguien llama",
   "items": [
     {"icono": "phone-in", "titulo": "El cliente llama", "texto": "A su número de siempre: el de Google y el de sus camionetas."},
     {"icono": "mic", "titulo": "Aviso de grabación", "texto": "Un mensaje corto, en inglés y español, avisa que la llamada se graba, como pide la ley de California."},
     {"icono": "users", "titulo": "Contesta su equipo", "texto": "Suena en el celular de quien le toca, como siempre.",
      "alt": {"icono": "bot", "titulo": "Asistente automático", "texto": "Si nadie contesta, de noche o en fin de semana."}},
     {"icono": "doc", "titulo": "Queda por escrito", "texto": "La llamada se guarda grabada y escrita, palabra por palabra."},
     {"icono": "tag", "titulo": "Resumen en dos líneas", "texto": "Qué pidió el cliente y en qué quedó: AGENDÓ, COTIZÓ, SEGUIMIENTO o NO LE INTERESA."}],
   "pie": "Minutos después de colgar, ya está en su celular."},
  {"t": "tarjetas", "cols": 3, "items": [
     {"icono": "moon", "titulo": "El asistente", "texto": "Dice que es un asistente automático, toma nombre, dirección y qué quiere limpiar, y deja la cita o el recado. No da precios."},
     {"icono": "bell", "titulo": "Aviso de cliente nuevo", "texto": "Cada cliente nuevo le llega a usted por texto al momento, con nombre, teléfono, ciudad y servicio."},
     {"icono": "swap", "titulo": "Su número sigue siendo suyo", "texto": "Se pasa al sistema con una autorización firmada por usted. Si algún día se va, se lo lleva."}]},
]},
# ───────────────────────────── FASE 1 · 2 de 5 — quién contestó
{"id": "f1-equipo", "fase": 1, "bloques": [
  {"t": "encabezado", "kicker": "Fase 1 · Control de llamadas · 2 de 5", "titulo": "Usted sabe quién contestó", "acento": "cada llamada.",
   "lead": "Cada persona contesta con su propia cuenta. Al colgar marca en qué quedó y el sistema hace lo que sigue."},
  {"t": "ramas",
   "origen": {"icono": "phone", "titulo": "Termina la llamada", "texto": "En el celular ya aparece la llamada, con el resumen y el nombre de quien contestó. Solo se marca en qué quedó:"},
   "opciones": [
     {"etiqueta": "AGENDÓ", "clave": "agendo", "icono": "calendar-check",
      "dispara": ["La cita cae en la agenda", "Al cliente le llega su confirmación", "A usted le llega el aviso"]},
     {"etiqueta": "COTIZÓ", "clave": "cotizo", "icono": "doc",
      "dispara": ["Queda en la lista de cotizaciones", "Arranca el seguimiento (Fase 2)", "Usted ve cuánto hay cotizado"]},
     {"etiqueta": "SEGUIMIENTO", "clave": "seguimiento", "icono": "clock",
      "dispara": ["Se pone la fecha para volver a llamar", "Ese día se le recuerda", "Si nadie llama, le avisa a usted"]},
     {"etiqueta": "NO LE INTERESA", "clave": "no", "icono": "x",
      "dispara": ["Se guarda con el motivo", "No le vuelven a llegar mensajes", "Cuenta en el reporte del lunes"]}]},
  {"t": "maqueta", "titulo": "Así lo ve una persona de su equipo en el celular",
   "columnas": ["Hora", "Cliente", "Resumen de la llamada", "En qué quedó"], "estado_col": 3,
   "filas": [["8:15 AM", "Sra. Martínez · Lodi", "Lavado de casa de un piso y limpieza del driveway; quiere antes del sábado.", "AGENDÓ · jue 9:00"],
             ["11:40 AM", "Sr. Johnson · Stockton", "Ventanas por fuera, casa de dos pisos; va a mandar fotos.", "SEGUIMIENTO · vie"],
             ["2:20 PM", "Oficina dental · Galt", "Banquetas y entrada del local una vez al mes.", "COTIZÓ"]],
   "pie": "Cada persona ve solo sus llamadas. Usted ve las de todos."},
]},
# ───────────────────────────── FASE 1 · 3 de 5 — la pantalla del dueño
{"id": "f1-direccion", "fase": 1, "bloques": [
  {"t": "encabezado", "kicker": "Fase 1 · Control de llamadas · 3 de 5", "titulo": "Su día completo,", "acento": "sin preguntar.",
   "lead": "Desde su celular: los trabajos de hoy y de la semana, qué está confirmado y quién de su equipo contestó qué."},
  {"t": "maqueta", "titulo": "Su pantalla · Hoy, jueves",
   "columnas": ["Hora", "Trabajo", "Estado", "Lo agendó"], "estado_col": 2,
   "filas": [["9:00 AM", "Lavado de casa + driveway · Lodi", "✓ Confirmada", "Persona 2"],
             ["12:30 PM", "Ventanas por fuera · Stockton", "✓ Confirmada", "Asistente (nadie contestó)"],
             ["3:30 PM", "Estimado en sitio · Galt", "⏳ Sin confirmar", "Persona 3"]],
   "pie": "Con un toque en cada trabajo: dirección, mapa, fotos del cliente y la llamada completa."},
  {"t": "tarjetas", "cols": 4, "items": [
     {"icono": "calendar", "titulo": "Hoy y la semana", "texto": "Cada trabajo con su estado: agendado, confirmado, terminado o cobrado."},
     {"icono": "users", "titulo": "Quién hizo qué", "texto": "Cuántas llamadas contestó cada quien y en qué quedaron."},
     {"icono": "bell", "titulo": "Avisos al momento", "texto": "Cita nueva, cliente que pidió cambio, llamada perdida y cotización grande sin respuesta."},
     {"icono": "message", "titulo": "Todo el historial", "texto": "Cada llamada, texto y foto del cliente, en orden, en una sola pantalla."}]},
  {"t": "nota", "tono": "resuelve", "texto": "**Lo que usted gana:** deja de ser el único que sabe todo. Puede estar en campo, de viaje o con su familia y saber exactamente qué está pasando en su negocio."},
]},
# ───────────────────────────── FASE 1 · 4 de 5 — la cita de principio a fin
{"id": "f1-cita", "fase": 1, "bloques": [
  {"t": "encabezado", "kicker": "Fase 1 · Control de llamadas · 4 de 5", "titulo": "La cita,", "acento": "de principio a fin.",
   "lead": "Desde que se agenda hasta que su equipo llega a la casa, sin tener que llamar para confirmar."},
  {"t": "flujo", "titulo": "Una cita, paso por paso",
   "items": [
     {"icono": "calendar-plus", "titulo": "Se agenda", "texto": "Quien contestó o el asistente la ponen en la agenda."},
     {"icono": "camera", "titulo": "Fotos del cliente", "texto": "Le llega un link para mandar fotos de la casa o del área. Usted cotiza sin manejar hasta allá."},
     {"icono": "mail", "titulo": "Confirmación", "texto": "Al cliente le llega con dos botones: Confirmo / Cambiar."},
     {"icono": "bell", "titulo": "Recordatorios", "texto": "Un día antes y la mañana del trabajo, al cliente y a quien va a ir."},
     {"icono": "map-pin", "titulo": "El trabajo", "texto": "Su equipo llega con dirección, mapa, fotos y lo que se habló en la llamada."}]},
  {"t": "tarjetas", "cols": 3, "items": [
     {"icono": "map", "titulo": "Días por zona", "texto": "Se pueden apartar días para Lodi, Stockton y Galt, para no cruzar la zona dos veces el mismo día."},
     {"icono": "rain", "titulo": "Cambios por lluvia", "texto": "Si un trabajo se mueve por el clima, el cliente recibe el aviso y elige otra fecha con un toque."},
     {"icono": "message", "titulo": "Mensajes de texto", "texto": "Las compañías de teléfono tardan de 2 a 4 semanas en aprobar los textos. Mientras, todo sale por correo. El cliente da su permiso por escrito."}]},
]},
# ───────────────────────────── FASE 1 · 5 de 5 — cierre
{"id": "f1-cierre", "fase": 1, "bloques": [
  {"t": "encabezado", "kicker": "Fase 1 · Control de llamadas · 5 de 5", "titulo": "Fase 1,", "acento": "lo que usted recibe.",
   "lead": "Es lo que usted pidió y la base de todo: las demás fases se conectan a lo que se arma aquí."},
  {"t": "gana", "items": ["Ninguna llamada se queda sin respuesta, ni de noche ni en fin de semana",
                          "Sabe quién contestó cada llamada y qué se le prometió al cliente",
                          "Su equipo deja de depender de usted para saber qué sigue"]},
  {"t": "cierre", "fase": 1, "precio_clave": "f1", "pagos": "50% al iniciar · 50% al terminar",
   "tiempo": "3 a 5 semanas. Pasar el número y aprobar los textos toma de 2 a 4.",
   "incluye": ["Su mismo número, con cada llamada grabada y escrita",
               "Asistente que contesta cuando nadie puede",
               "4 cuentas: usted y tres personas de su equipo",
               "Aviso a su celular de cada cliente nuevo",
               "Su pantalla con el día, la semana y quién hizo qué",
               "Confirmación y recordatorios de cada cita",
               "Link para que el cliente mande fotos",
               "Capacitación a su equipo"]},
  NOTAS_FASE,
]},
# ───────────────────────────── FASE 2 · 1 de 3 — cotización y seguimiento
{"id": "f2-cotizacion", "fase": 2, "bloques": [
  {"t": "encabezado", "kicker": "Fase 2 · Cotizaciones y cobro · 1 de 3", "titulo": "La cotización", "acento": "no se enfría.",
   "lead": "La cotización sale con su logo y, si el cliente no contesta, el sistema le da seguimiento solo."},
  {"t": "nota", "tono": "resuelve", "texto": "**Resuelve:** trabajos casi ganados que se pierden porque nadie volvió a escribirle al cliente."},
  {"t": "flujo", "titulo": "Una cotización, del envío a la respuesta",
   "items": [
     {"icono": "doc", "titulo": "Sale la cotización", "texto": "Con su logo, el servicio, el precio y un botón para aceptarla."},
     {"icono": "clock", "titulo": "Día 2", "texto": "Mensaje corto para saber si la pudo ver y si le agendamos."},
     {"icono": "clock", "titulo": "Día 5", "texto": "Segundo recordatorio, con fotos de antes y después de un trabajo parecido."},
     {"icono": "clock", "titulo": "Día 10", "texto": "Último mensaje para dejarla pendiente para más adelante."},
     {"icono": "bell", "titulo": "Aviso a usted", "texto": "Si una cotización grande no tiene respuesta, le llega el aviso para llamar en persona."}],
   "pie": "Si el cliente contesta o acepta en cualquier momento, los mensajes se detienen solos."},
  {"t": "tarjetas", "cols": 2, "items": [
     {"icono": "check", "titulo": "Acepta con un toque", "texto": "Al aceptar, el trabajo se agenda y su equipo lo ve en su ruta. Sin volver a llamar."},
     {"icono": "pause", "titulo": "Sin molestar al cliente", "texto": "Si el cliente contesta, agenda o dice que no, el sistema deja de escribirle. Siempre puede darse de baja."}]},
]},
# ───────────────────────────── FASE 2 · 2 de 3 — recibos y cobro
{"id": "f2-recibos", "fase": 2, "bloques": [
  {"t": "encabezado", "kicker": "Fase 2 · Cotizaciones y cobro · 2 de 3", "titulo": "Trabajo terminado,", "acento": "cobrado el mismo día.",
   "lead": "Cuando su equipo marca el trabajo como terminado, el recibo sale solo con un link para pagar. Se acabaron los papeles perdidos."},
  {"t": "nota", "tono": "resuelve", "texto": "**Resuelve:** cobros que se atrasan y recibos a mano que se pierden."},
  {"t": "flujo", "titulo": "Del trabajo terminado al pago",
   "items": [
     {"icono": "check", "titulo": "Terminado", "texto": "Su equipo lo marca desde el celular, con las fotos de después."},
     {"icono": "file-plus", "titulo": "Sale el recibo", "texto": "Con su logo, el servicio, la dirección y el monto, por texto o correo."},
     {"icono": "link", "titulo": "Paga desde el celular", "texto": "Con tarjeta, en la cuenta de cobro de su negocio (Square o Stripe)."},
     {"icono": "bell", "titulo": "Aviso de pago", "texto": "A usted le llega el aviso cuando el cliente paga."}]},
  {"t": "tarjetas", "cols": 3, "items": [
     {"icono": "house", "titulo": "Recibo para casas", "texto": "Claro y corto, para el cliente de casa."},
     {"icono": "handshake", "titulo": "Recibo para negocios", "texto": "Para locales y oficinas, con los datos que piden para pagar."},
     {"icono": "clock", "titulo": "Recordatorio de cobro", "texto": "Si el pago no llega en los días que usted decida, el cliente recibe un recordatorio amable."}]},
]},
# ───────────────────────────── FASE 2 · 3 de 3 — cierre
{"id": "f2-cierre", "fase": 2, "bloques": [
  {"t": "encabezado", "kicker": "Fase 2 · Cotizaciones y cobro · 3 de 3", "titulo": "Fase 2,", "acento": "lo que usted recibe.",
   "lead": "Se conecta a las llamadas y las citas de la Fase 1."},
  {"t": "gana", "items": ["Más cotizaciones cerradas sin perseguir a nadie",
                          "El dinero entra el mismo día que se termina el trabajo",
                          "Se acabaron los recibos a mano y los papeles perdidos"]},
  {"t": "cierre", "fase": 2, "precio_clave": "f2", "pagos": "50% al iniciar · 50% al terminar",
   "tiempo": "2 a 3 semanas, después de la Fase 1.",
   "incluye": ["Cotización con su logo y botón para aceptar",
               "Seguimiento solo a los 2, 5 y 10 días",
               "Aviso a usted cuando una cotización grande se enfría",
               "Recibo automático al terminar, para casas y para negocios",
               "Pago con tarjeta desde el celular",
               "Recordatorio de cobro y aviso de pago"]},
  NOTAS_FASE,
]},
# ───────────────────────────── FASE 3 · 1 de 2 — el día en campo
{"id": "f3-campo", "fase": 3, "bloques": [
  {"t": "encabezado", "kicker": "Fase 3 · Equipo en campo · 1 de 2", "titulo": "Su equipo sabe a dónde ir", "acento": "sin llamarle.",
   "lead": "Cada quien ve su ruta del día en el celular y deja cada trabajo con fotos de antes y después."},
  {"t": "nota", "tono": "resuelve", "texto": "**Resuelve:** llamadas de su equipo para preguntar a dónde ir, y no tener pruebas si un cliente reclama."},
  {"t": "flujo", "titulo": "Un día de trabajo",
   "items": [
     {"icono": "map", "titulo": "La ruta del día", "texto": "Cada persona ve sus trabajos en orden, con dirección y notas."},
     {"icono": "map-pin", "titulo": "Vamos en camino", "texto": "Con un toque, al cliente le llega el aviso de que ya van para allá."},
     {"icono": "camera", "titulo": "Antes y después", "texto": "Fotos desde el celular, guardadas con fecha en el trabajo correcto."},
     {"icono": "check", "titulo": "Terminado", "texto": "Al marcarlo, sale el recibo (Fase 2) y la petición de reseña (Fase 4)."},
     {"icono": "user", "titulo": "Usted lo ve", "texto": "Todos los trabajos del día en una pantalla, con la última foto de cada uno."}]},
  {"t": "tarjetas", "cols": 3, "items": [
     {"icono": "shield", "titulo": "Fotos que lo protegen", "texto": "Si un cliente dice que algo no se limpió o se dañó, las fotos con fecha lo muestran."},
     {"icono": "camera", "titulo": "Fotos que venden", "texto": "Los mejores antes y después quedan listos para sus redes y sus anuncios."},
     {"icono": "folder", "titulo": "Todo guardado por cliente", "texto": "Cada casa con su historial de trabajos y fotos, con copia de seguridad."}]},
]},
# ───────────────────────────── FASE 3 · 2 de 2 — cierre
{"id": "f3-cierre", "fase": 3, "bloques": [
  {"t": "encabezado", "kicker": "Fase 3 · Equipo en campo · 2 de 2", "titulo": "Fase 3,", "acento": "lo que usted recibe.",
   "lead": "Lleva el sistema de la oficina al campo: lo que pasa en cada casa queda con foto."},
  {"t": "gana", "items": ["Menos llamadas de su equipo para preguntar qué sigue",
                          "Pruebas con fecha si un cliente reclama",
                          "Fotos de antes y después listas para su publicidad"]},
  {"t": "cierre", "fase": 3, "precio_clave": "f3", "pagos": "50% al iniciar · 50% al terminar",
   "tiempo": "2 a 3 semanas, después de la Fase 1.",
   "incluye": ["Ruta del día en el celular de cada persona",
               "Aviso \"vamos en camino\" al cliente",
               "Fotos de antes y después guardadas por trabajo",
               "Botón de terminado que manda el recibo y pide la reseña",
               "Su pantalla con todos los trabajos del día",
               "Historial por cliente con copia de seguridad"]},
  NOTAS_FASE,
]},
# ───────────────────────────── FASE 4 · 1 de 2 — clientes que regresan
{"id": "f4-regresan", "fase": 4, "bloques": [
  {"t": "encabezado", "kicker": "Fase 4 · Clientes que regresan · 1 de 2", "titulo": "Cada trabajo terminado", "acento": "trae el siguiente.",
   "lead": "El cliente que ya lo conoce es el trabajo más fácil de ganar. El sistema se lo recuerda en el momento justo."},
  {"t": "nota", "tono": "resuelve", "texto": "**Resuelve:** clientes que no vuelven a llamar y pocas reseñas en Google."},
  {"t": "flujo", "titulo": "Después de terminar el trabajo",
   "items": [
     {"icono": "check", "titulo": "Trabajo terminado", "texto": "Su equipo lo marca desde el celular."},
     {"icono": "star", "titulo": "Reseña en Google", "texto": "Un mensaje de agradecimiento con el link directo para dejar su reseña."},
     {"icono": "heart", "titulo": "Recomendación", "texto": "Se le invita a recomendarlo con un vecino o un familiar."},
     {"icono": "repeat", "titulo": "Siguiente limpieza", "texto": "A los 6 o 12 meses, según el servicio, le llega su recordatorio con un botón para agendar."}]},
  {"t": "tarjetas", "cols": 3, "items": [
     {"icono": "chart", "titulo": "Reporte cada lunes", "texto": "Llamadas, citas, cotizaciones, trabajos, lo cobrado y lo pendiente, y quién de su equipo hizo qué."},
     {"icono": "clipboard", "titulo": "Sabe qué le trae clientes", "texto": "Al cliente nuevo se le pregunta una vez cómo lo conoció: recomendación, Google o anuncios."},
     {"icono": "shield", "titulo": "Reseñas sin riesgo", "texto": "Se le pide a todos los clientes, sin regalar nada a cambio, como pide Google."}]},
]},
# ───────────────────────────── FASE 4 · 2 de 2 — cierre
{"id": "f4-cierre", "fase": 4, "bloques": [
  {"t": "encabezado", "kicker": "Fase 4 · Clientes que regresan · 2 de 2", "titulo": "Fase 4,", "acento": "lo que usted recibe.",
   "lead": "Usa los trabajos terminados para traer reseñas y trabajo repetido, sin salir a buscarlo."},
  {"t": "gana", "items": ["Clientes que regresan solos cada temporada",
                          "Más reseñas y más arriba en Google",
                          "Cada lunes sabe cómo le fue a su negocio"]},
  {"t": "cierre", "fase": 4, "precio_clave": "f4", "pagos": "50% al iniciar · 50% al terminar",
   "tiempo": "1 a 2 semanas, después de la Fase 1.",
   "incluye": ["Petición de reseña en Google al terminar cada trabajo",
               "Invitación a recomendarlo con vecinos y familiares",
               "Recordatorio de la siguiente limpieza a los 6 o 12 meses",
               "Reporte de cada lunes",
               "Pregunta \"¿cómo nos conoció?\" a cada cliente nuevo"]},
  NOTAS_FASE,
]},
# ───────────────────────────── INVERSIÓN
{"id": "inversion", "fase": 0, "bloques": [
  {"t": "encabezado", "kicker": "Inversión", "titulo": "Usted elige,", "acento": "fase por fase.",
   "lead": "Cada fase se contrata aparte, con contrato firmado: 50% al iniciar y 50% al terminar. Se empieza por la Fase 1 y las demás se deciden después."},
  {"t": "inversion",
   "filas": [{"fase": 1, "titulo": "Fase 1 · Control de llamadas", "desc": "Ninguna llamada perdida, quién contestó y qué se prometió, aviso de cada cliente nuevo y citas confirmadas.", "precio_clave": "f1"},
             {"fase": 2, "titulo": "Fase 2 · Cotizaciones y cobro", "desc": "Cotizaciones con seguimiento solo, recibo al terminar y pago desde el celular.", "precio_clave": "f2"},
             {"fase": 3, "titulo": "Fase 3 · Equipo en campo", "desc": "Ruta del día, aviso de camino y fotos de antes y después guardadas.", "precio_clave": "f3"},
             {"fase": 4, "titulo": "Fase 4 · Clientes que regresan", "desc": "Reseñas en Google, recomendaciones, recordatorio de la siguiente limpieza y reporte del lunes.", "precio_clave": "f4"}],
   "mensual": [{"titulo": "Mensualidad con asistente", "desc": "El asistente que contesta cuando nadie puede, las llamadas escritas, su pantalla, reportes, soporte y una mejora chica al mes.", "precio_clave": "mens_ia"},
               {"titulo": "Mensualidad sin asistente", "desc": "Todo lo anterior, sin el asistente.", "precio_clave": "mens_sin"}],
   "notas": ["La mensualidad no sube cuando agrega las Fases 2, 3 y 4.",
             "Incluye un volumen normal de llamadas y mensajes. Se revisa con usted al primer mes; si sube mucho, lo extra se cobra al costo, sin ganancia.",
             "Su número y su información son suyos. Si un día se va, se lleva el número y una copia de sus datos.",
             "Todo trabajo inicia con contrato firmado."]},
]},
# ───────────────────────────── MEJORAS + CONTACTO
{"id": "mejoras", "fase": 0, "bloques": [
  {"t": "encabezado", "kicker": "Su lista de mejoras", "titulo": "Lo que podemos", "acento": "sumar después.",
   "lead": "Cada mes incluye una mejora chica. Aquí van algunas ideas; anote las suyas y las vamos sumando."},
  {"t": "mejoras", "lineas": 6, "ideas": [
     {"icono": "repeat", "titulo": "Planes de mantenimiento", "texto": "Clientes con plan fijo: limpieza cada 3, 6 o 12 meses, con visita agendada y cobro automático."},
     {"icono": "handshake", "titulo": "Cuentas de negocios", "texto": "Locales y oficinas con limpieza mensual y reporte con fotos para el dueño del negocio."},
     {"icono": "globe", "titulo": "Página para pedir cotización", "texto": "Cuando usted decida tener website, las cotizaciones entran directo a este mismo sistema."},
     {"icono": "rain", "titulo": "Avisos por temporada", "texto": "Antes de las lluvias o del polen, aviso a clientes anteriores para agendar a tiempo."}]},
  {"t": "contacto", "titulo": "Cualquier duda, aquí estamos.", "sub": "Tony maneja cada cuenta directamente.",
   "nombre": "José Antonio Torres", "tel": "(209) 850-5872", "correo": "adsynciaagency@gmail.com"},
]},
# ───────────────────────────── PREGUNTAS Y NOTAS (van al final; sin precios)
{"id": "reunion-preguntas-1", "fase": 0, "bloques": [
  {"t": "encabezado", "kicker": "Para su presupuesto final · 1 de 2", "titulo": "Unas preguntas", "acento": "para su equipo.",
   "lead": "Con sus respuestas ajustamos el presupuesto final a la medida de su compañía. En cada fase marque si la necesita."},
  {"t": "preguntas", "decide": "¿La necesita?", "opciones": ["Sí", "No", "Tal vez"], "grupos": [
     {"fase": 0, "titulo": "Su equipo", "icono": "users", "preguntas": [
        "¿Quiénes son las 4 personas que van a usar el sistema y qué hace cada una?",
        "¿Quién contesta las llamadas hoy, y desde qué teléfono?",
        "¿Quién será el contacto para armar el sistema?"]},
     {"fase": 1, "decide": True, "preguntas": [
        "¿Cuántas llamadas entran en un día normal, y en temporada alta?",
        "Su número principal: ¿es fijo o celular, y a nombre de quién está?",
        "¿Usan algún calendario o app para la agenda?"]},
     {"fase": 2, "decide": True, "preguntas": [
        "¿Cuántas cotizaciones manda en una semana normal?",
        "¿Cómo cobra hoy: efectivo, Zelle, tarjeta o cheque?",
        "¿Tiene cuenta de Square o Stripe?"]}]},
]},
{"id": "reunion-preguntas-2", "fase": 0, "bloques": [
  {"t": "encabezado", "kicker": "Para su presupuesto final · 2 de 2", "titulo": "Trabajos, clientes", "acento": "y programas.",
   "lead": "Lo que nos ayuda a calcular cuántas cuentas, trabajos y conexiones lleva su sistema."},
  {"t": "preguntas", "decide": "¿La necesita?", "opciones": ["Sí", "No", "Tal vez"], "grupos": [
     {"fase": 3, "decide": True, "preguntas": [
        "¿Cuántos trabajos hacen en un día normal?",
        "¿Cuántas personas salen a campo y en cuántas camionetas?",
        "¿Cuánto tiempo quiere guardar las fotos de cada trabajo?"]},
     {"fase": 4, "decide": True, "preguntas": [
        "¿Cada cuánto le conviene que regrese un cliente, según el servicio?",
        "¿Tiene clientes de negocio con limpieza fija?"]},
     {"fase": 0, "titulo": "Programas que ya usa", "icono": "monitor", "preguntas": [
        "¿Ya tiene perfil de Google Business? ¿Quién lo maneja?",
        "¿Con qué programa factura o lleva la contabilidad?",
        "¿Usan WhatsApp Business o WhatsApp normal?"]}]},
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
    return f"${PRECIOS[clave]:,}"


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
