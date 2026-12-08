# Contenido del "Sistema por fases" para FULL ACCESS 360 EXTERIOR CLEANING — 8 dic 2026, Claude Code.
# Base: sistema de Form & Function (Alberto) y formato del skill propuesta-automatizacion-fases (mismo modelo de bloques).
# En la Mac se puede generar con el motor del skill copiando este archivo a la carpeta "sistema" de la propuesta.
# Fuente: lo que el dueño le contó a Tony (quiere control de quién toma cada llamada, sistema para 4 personas,
#         sin website por ahora; trabaja Lodi, Stockton, Galt y ciudades vecinas) + ajuste de automatizaciones a
#         limpieza exterior (aviso de lead, recibos, recordatorio de limpieza recurrente, reseña en Google).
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
    "fase_nombre": {0: "El sistema", 1: "Fase 1 · Llamadas y oficina conectada", 2: "Fase 2 · Cotizaciones, recibos y cobro",
                    3: "Fase 3 · Equipo en campo", 4: "Fase 4 · Clientes que regresan y reseñas"},
    "fase_corto": {1: "Fase 1", 2: "Fase 2", 3: "Fase 3", 4: "Fase 4"},
    "o_bien": "o bien",
    "dispara": "Lo que pasa solo",
    "ejemplo": "Ejemplo · datos ficticios",
    "incluye": "Lo que incluye",
    "tiempo": "Tiempo",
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
   "texto": "Un solo sistema que conecta las llamadas, las cotizaciones, el equipo en campo y los clientes que regresan, para que usted sepa en todo momento quién contestó, qué se prometió y qué trabajo sigue. Se construye por fases: usted decide cuál y cuándo.",
   "para": "Preparado para **Full Access 360 Exterior Cleaning** · Lodi, Stockton, Galt y ciudades vecinas · Por José Antonio Torres, AdSync AI Agency",
   "chips": [{"texto": "Fase 1 · Llamadas y oficina conectada", "fase": 1},
             {"texto": "Fase 2 · Cotizaciones, recibos y cobro", "fase": 2},
             {"texto": "Fase 3 · Equipo en campo", "fase": 3},
             {"texto": "Fase 4 · Clientes que regresan y reseñas", "fase": 4}]},
]},
# ───────────────────────────── DIAGNÓSTICO
{"id": "diagnostico", "fase": 0, "bloques": [
  {"t": "encabezado", "kicker": "Lo que nos contó", "titulo": "Un equipo que ya trabaja", "acento": "en toda la zona.",
   "lead": "Limpieza exterior en Lodi, Stockton, Galt y las ciudades vecinas de San Joaquin y Sacramento, con un equipo de cuatro personas."},
  {"t": "nota", "tono": "fase", "texto": "**Lo que usted pidió:** un sistema que le dé el control de quién toma cada llamada, qué se le dijo al cliente y en qué quedó. Eso es la Fase 1. Lo demás se suma cuando usted decida."},
  {"t": "encabezado", "kicker": "Dónde se va el trabajo", "titulo": "Lo que hoy depende", "acento": "de la memoria.",
   "lead": "No es falta de clientes: es que cada llamada, cotización y recordatorio pasa por el teléfono de alguien."},
  {"t": "problemas", "items": [
     {"n": "01", "titulo": "No se sabe quién contestó", "texto": "Cuando entra una llamada, no queda registro de quién la tomó, qué pidió el cliente ni qué precio se le dio. Si el cliente vuelve a llamar, hay que empezar de cero."},
     {"n": "02", "titulo": "Llamadas que se pierden en campo", "texto": "Con la máquina prendida o las manos ocupadas no se oye el teléfono. Una llamada sin contestar casi siempre es un cliente que le marca a otro."},
     {"n": "03", "titulo": "Cotizaciones sin seguimiento", "texto": "Se manda el precio por texto y, si el cliente no contesta, nadie vuelve a escribirle. No hay lista de quién está pendiente ni desde cuándo."},
     {"n": "04", "titulo": "Clientes que no regresan", "texto": "La limpieza exterior se repite cada 6 o 12 meses. Si nadie le recuerda al cliente, cuando le toca otra vez ya no se acuerda de quién se la hizo."}],
   "fuente": "Fuentes: lo que nos platicó sobre cómo trabaja hoy y lo que vemos en otros negocios de servicios en campo."},
]},
# ───────────────────────────── MAPA DEL SISTEMA
{"id": "mapa", "fase": 0, "bloques": [
  {"t": "encabezado", "kicker": "Cómo funciona todo junto", "titulo": "Cuatro personas,", "acento": "un solo sistema.",
   "lead": "Cada quien ve solo lo que le toca. Lo que hace uno le llega solo al que sigue."},
  {"t": "roles",
   "centro": {"icono": "monitor", "titulo": "El sistema", "texto": "Guarda cada llamada, cotización, foto, recibo y reseña en un solo lugar."},
   "roles": [
     {"icono": "user", "titulo": "Dirección", "sub": "el dueño", "texto": "Ve todo: quién contestó cada llamada, qué se cotizó, la agenda del día y qué trabajos se terminaron."},
     {"icono": "users", "titulo": "Quien contesta", "sub": "una cuenta por persona", "texto": "Sus llamadas con el resumen. Marca qué pasó y agenda; el sistema manda confirmaciones y recordatorios."},
     {"icono": "wrench", "titulo": "El equipo en campo", "sub": "desde el celular", "texto": "Su ruta del día, fotos de antes y después, y el botón de \"terminado\"."},
     {"icono": "house", "titulo": "El cliente", "sub": "sin contraseñas", "texto": "Confirma su cita con un toque, recibe su recibo, deja su reseña y le llega el recordatorio cuando le toca otra vez."}]},
  {"t": "recorrido", "titulo": "El recorrido de un cliente, de la primera llamada a la siguiente limpieza",
   "pasos": [{"texto": "Llama", "fase": 1}, {"texto": "Se agenda", "fase": 1}, {"texto": "Confirma", "fase": 1},
             {"texto": "Cotización", "fase": 2}, {"texto": "Seguimiento", "fase": 2}, {"texto": "Trabajo con fotos", "fase": 3},
             {"texto": "Recibo y pago", "fase": 2}, {"texto": "Reseña", "fase": 4}, {"texto": "Siguiente limpieza", "fase": 4}]},
]},
# ───────────────────────────── FASE 1 · 1 de 5 — el número y las llamadas
{"id": "f1-llamadas", "fase": 1, "bloques": [
  {"t": "encabezado", "kicker": "Fase 1 · Llamadas y oficina conectada · 1 de 5", "titulo": "Ninguna llamada", "acento": "se pierde.",
   "lead": "Su número de siempre, con cada llamada grabada, escrita y resumida. Si nadie contesta, contesta un asistente automático."},
  {"t": "flujo", "titulo": "Qué pasa cuando alguien llama",
   "items": [
     {"icono": "phone-in", "titulo": "El cliente llama", "texto": "A su número de siempre: el mismo de Google y de sus camionetas."},
     {"icono": "mic", "titulo": "Aviso de grabación", "texto": "Un mensaje corto, en inglés y español, avisa que la llamada se graba, como pide la ley de California."},
     {"icono": "users", "titulo": "Contesta su equipo", "texto": "Suena en el celular de quien le toca, como siempre.",
      "alt": {"icono": "bot", "titulo": "Asistente automático", "texto": "Si nadie contesta, fuera de horario y en fines de semana."}},
     {"icono": "doc", "titulo": "Se graba y se escribe", "texto": "La llamada queda grabada y convertida a texto, palabra por palabra."},
     {"icono": "tag", "titulo": "Resumen con etiqueta", "texto": "Dos líneas de qué pidió el cliente: AGENDÓ, COTIZÓ, SEGUIMIENTO o NO LE INTERESA."}],
   "pie": "Todo esto aparece en el portal minutos después de colgar."},
  {"t": "tarjetas", "cols": 3, "items": [
     {"icono": "moon", "titulo": "El asistente cuando nadie contesta", "texto": "Dice que es un asistente automático, toma nombre, dirección, ciudad y qué quiere limpiar, y deja la cita o el recado. No da precios."},
     {"icono": "bell", "titulo": "Aviso de lead al momento", "texto": "Cada llamada nueva le llega a usted por texto con nombre, teléfono, ciudad y servicio. Ningún cliente se queda esperando."},
     {"icono": "swap", "titulo": "Su número sigue siendo suyo", "texto": "Se traslada a nuestro sistema con una carta de autorización a nombre de la compañía. Si algún día se va, se lo lleva."}]},
]},
# ───────────────────────────── FASE 1 · 2 de 5 — portal de quien contesta
{"id": "f1-equipo", "fase": 1, "bloques": [
  {"t": "encabezado", "kicker": "Fase 1 · Llamadas y oficina conectada · 2 de 5", "titulo": "Usted sabe quién contestó", "acento": "cada llamada.",
   "lead": "Cada persona contesta desde la app del sistema con su propia cuenta. Al colgar marca qué pasó y, con un toque, el sistema hace lo que sigue."},
  {"t": "ramas",
   "origen": {"icono": "phone", "titulo": "Termina la llamada", "texto": "En el portal ya está la llamada, con el resumen y el nombre de quien contestó. La persona elige qué pasó:"},
   "opciones": [
     {"etiqueta": "AGENDÓ", "clave": "agendo", "icono": "calendar-check",
      "dispara": ["La cita cae en la agenda", "Al cliente le llega su confirmación", "A usted le llega el aviso: cita nueva"]},
     {"etiqueta": "COTIZÓ", "clave": "cotizo", "icono": "doc",
      "dispara": ["Entra a \"cotizaciones abiertas\" con su monto", "Arranca el seguimiento (Fase 2)", "Usted ve cuánto hay cotizado"]},
     {"etiqueta": "SEGUIMIENTO", "clave": "seguimiento", "icono": "clock",
      "dispara": ["Se pone la fecha para volver a llamar", "Ese día el portal se lo recuerda", "Si nadie lo atiende, le avisa a usted"]},
     {"etiqueta": "NO LE INTERESA", "clave": "no", "icono": "x",
      "dispara": ["Se archiva con el motivo", "No le vuelven a llegar mensajes", "Cuenta en el reporte del lunes"]}]},
  {"t": "maqueta", "titulo": "Así se ve el portal de una persona del equipo",
   "columnas": ["Hora", "Cliente", "Resumen de la llamada", "Resultado"], "estado_col": 3,
   "filas": [["8:15 AM", "Sra. Martínez · Lodi", "Lavado de casa de un piso y limpieza del driveway; quiere antes del sábado.", "AGENDÓ · jue 9:00"],
             ["11:40 AM", "Sr. Johnson · Stockton", "Ventanas por fuera, casa de dos pisos; va a mandar fotos.", "SEGUIMIENTO · vie"],
             ["2:20 PM", "Oficina dental · Galt", "Banquetas y entrada del local una vez al mes.", "COTIZÓ"]],
   "pie": "Cada persona ve solo sus llamadas; usted ve las de todos."},
]},
# ───────────────────────────── FASE 1 · 3 de 5 — portal de dirección
{"id": "f1-direccion", "fase": 1, "bloques": [
  {"t": "encabezado", "kicker": "Fase 1 · Llamadas y oficina conectada · 3 de 5", "titulo": "Su día completo,", "acento": "sin preguntar.",
   "lead": "Desde el celular: los trabajos de hoy y de la semana, qué está confirmado, quién de su equipo contestó qué y de qué se habló en cada llamada."},
  {"t": "maqueta", "titulo": "Portal de dirección · Hoy, jueves",
   "columnas": ["Hora", "Trabajo", "Estado", "Lo agendó"], "estado_col": 2,
   "filas": [["9:00 AM", "Lavado de casa + driveway · Lodi", "✓ Confirmada", "Persona 2"],
             ["12:30 PM", "Ventanas por fuera · Stockton", "✓ Confirmada", "Asistente (nadie contestó)"],
             ["3:30 PM", "Estimado en sitio · Galt", "⏳ Sin confirmar", "Persona 3"]],
   "pie": "Con un toque en cada trabajo: dirección, mapa, fotos del cliente y la llamada completa."},
  {"t": "tarjetas", "cols": 4, "items": [
     {"icono": "calendar", "titulo": "Hoy y la semana", "texto": "Cada trabajo con su estado: agendado, confirmado, terminado o cobrado."},
     {"icono": "users", "titulo": "Panel por persona", "texto": "Cuántas llamadas contestó cada quien, qué resultados marcó y de qué se habló."},
     {"icono": "bell", "titulo": "Avisos al momento", "texto": "Cita nueva, cita confirmada, cliente que pidió cambio, llamada perdida y cotización grande sin respuesta."},
     {"icono": "message", "titulo": "Todo el historial", "texto": "Cada llamada, texto y foto con el cliente, en orden, en una sola pantalla."}]},
]},
# ───────────────────────────── FASE 1 · 4 de 5 — la cita de principio a fin
{"id": "f1-cita", "fase": 1, "bloques": [
  {"t": "encabezado", "kicker": "Fase 1 · Llamadas y oficina conectada · 4 de 5", "titulo": "La cita,", "acento": "de principio a fin.",
   "lead": "Desde que se agenda hasta que su equipo llega a la casa, sin tener que llamar para confirmar."},
  {"t": "flujo", "titulo": "Una cita, paso por paso",
   "items": [
     {"icono": "calendar-plus", "titulo": "Se agenda", "texto": "Quien contestó o el asistente la ponen en la agenda."},
     {"icono": "camera", "titulo": "Fotos del cliente", "texto": "Le llega un link para mandar fotos de la casa o del área a limpiar. Usted cotiza sin manejar."},
     {"icono": "mail", "titulo": "Confirmación", "texto": "Le llega al cliente con dos botones: Confirmo / Cambiar."},
     {"icono": "bell", "titulo": "Recordatorios", "texto": "Un día antes y la mañana del trabajo, al cliente y a quien va a ir."},
     {"icono": "map-pin", "titulo": "El trabajo", "texto": "Su equipo llega con dirección, mapa, fotos y las notas de la llamada."}]},
  {"t": "tarjetas", "cols": 3, "items": [
     {"icono": "map", "titulo": "Días por zona", "texto": "Se pueden apartar días para Lodi, Stockton y Galt, para no cruzar la zona dos veces en un mismo día."},
     {"icono": "rain", "titulo": "Cambios por clima", "texto": "Si un trabajo se mueve por lluvia, el cliente recibe el aviso y elige nueva fecha con un toque."},
     {"icono": "message", "titulo": "Mensajes de texto", "texto": "Las telefónicas piden un registro que tarda de 2 a 4 semanas. Mientras tanto, todo sale por correo. El cliente autoriza los textos por escrito, nunca solo de palabra."}]},
]},
# ───────────────────────────── FASE 1 · 5 de 5 — cierre
{"id": "f1-cierre", "fase": 1, "bloques": [
  {"t": "encabezado", "kicker": "Fase 1 · Llamadas y oficina conectada · 5 de 5", "titulo": "Fase 1,", "acento": "lo que incluye.",
   "lead": "Es la base de todo y lo que usted pidió: el control de las llamadas. Las demás fases se conectan a lo que se arma aquí."},
  {"t": "cierre", "fase": 1, "precio_clave": "f1", "pagos": "50% al iniciar · 50% al terminar",
   "tiempo": "3 a 5 semanas. El traslado del número y el registro de los textos toman de 2 a 4.",
   "incluye": ["Traslado de su número a nuestro sistema (sigue siendo suyo) y aviso de grabación",
               "Grabación, transcripción y resumen de cada llamada",
               "Asistente automático cuando nadie contesta",
               "4 cuentas: usted y tres personas de su equipo",
               "Aviso de cada lead nuevo a su celular",
               "Portal de dirección: hoy, semana, panel por persona, avisos e historial",
               "Confirmación Confirmo / Cambiar, recordatorios y link para fotos del cliente",
               "Capacitación a su equipo"]},
  NOTAS_FASE,
]},
# ───────────────────────────── FASE 2 · 1 de 3 — cotización y seguimiento
{"id": "f2-cotizacion", "fase": 2, "bloques": [
  {"t": "encabezado", "kicker": "Fase 2 · Cotizaciones, recibos y cobro · 1 de 3", "titulo": "La cotización", "acento": "no se enfría.",
   "lead": "La cotización sale con su logo y, si el cliente no contesta, el sistema le da seguimiento solo."},
  {"t": "flujo", "titulo": "Una cotización, del envío a la respuesta",
   "items": [
     {"icono": "doc", "titulo": "Sale la cotización", "texto": "Con su logo, el servicio, el precio y un botón para aceptarla."},
     {"icono": "clock", "titulo": "Día 2", "texto": "Mensaje corto: ¿pudo ver la cotización? ¿Le agendamos?"},
     {"icono": "clock", "titulo": "Día 5", "texto": "Segundo recordatorio, con fotos de antes y después de un trabajo parecido."},
     {"icono": "clock", "titulo": "Día 10", "texto": "Último: ¿la dejamos pendiente para más adelante?"},
     {"icono": "bell", "titulo": "Aviso a usted", "texto": "Si una cotización grande no tiene respuesta, le llega el aviso para llamar en persona."}],
   "pie": "Si el cliente contesta o acepta en cualquier momento, el seguimiento se detiene solo."},
  {"t": "tarjetas", "cols": 2, "items": [
     {"icono": "check", "titulo": "Acepta con un toque", "texto": "Al aceptar, el trabajo se agenda y su equipo lo ve en su ruta. Sin volver a llamar."},
     {"icono": "pause", "titulo": "Sabe cuándo callarse", "texto": "Si el cliente contesta, agenda o dice que no, el sistema deja de escribirle. Siempre puede darse de baja."}]},
]},
# ───────────────────────────── FASE 2 · 2 de 3 — recibos y cobro
{"id": "f2-recibos", "fase": 2, "bloques": [
  {"t": "encabezado", "kicker": "Fase 2 · Cotizaciones, recibos y cobro · 2 de 3", "titulo": "Trabajo terminado,", "acento": "recibo en segundos.",
   "lead": "Cuando su equipo marca el trabajo como terminado, el recibo sale solo, con link para pagar. Se acabaron los papeles perdidos."},
  {"t": "flujo", "titulo": "Del trabajo terminado al pago",
   "items": [
     {"icono": "check", "titulo": "Terminado", "texto": "Su equipo lo marca desde el celular, con las fotos de después."},
     {"icono": "file-plus", "titulo": "Sale el recibo", "texto": "Con su logo, el servicio, la dirección y el monto, por texto o correo."},
     {"icono": "link", "titulo": "Paga con link", "texto": "Tarjeta desde el celular, con la cuenta de cobro de su negocio (Square o Stripe)."},
     {"icono": "bell", "titulo": "Aviso de pago", "texto": "A usted le llega el aviso cuando el cliente paga."}]},
  {"t": "tarjetas", "cols": 3, "items": [
     {"icono": "house", "titulo": "Recibo para casas", "texto": "Formato para el cliente residencial, claro y corto."},
     {"icono": "handshake", "titulo": "Recibo para negocios", "texto": "Formato comercial para locales y oficinas, con número de cuenta y datos de facturación."},
     {"icono": "clock", "titulo": "Recordatorio de cobro", "texto": "Si el pago no llega en los días que usted decida, el cliente recibe un recordatorio amable."}]},
]},
# ───────────────────────────── FASE 2 · 3 de 3 — cierre
{"id": "f2-cierre", "fase": 2, "bloques": [
  {"t": "encabezado", "kicker": "Fase 2 · Cotizaciones, recibos y cobro · 3 de 3", "titulo": "Fase 2,", "acento": "lo que incluye.",
   "lead": "Se conecta a las llamadas y las citas que deja la Fase 1."},
  {"t": "cierre", "fase": 2, "precio_clave": "f2", "pagos": "50% al iniciar · 50% al terminar",
   "tiempo": "2 a 3 semanas. Se arma cuando la Fase 1 ya está funcionando.",
   "incluye": ["Cotización con su logo y botón para aceptar",
               "Seguimiento automático a los 2, 5 y 10 días",
               "Aviso a usted cuando una cotización grande se enfría",
               "Recibo automático al terminar, formato casa y formato negocio",
               "Pago con link desde el celular (Square o Stripe)",
               "Recordatorio de cobro y aviso de pago"]},
  NOTAS_FASE,
]},
# ───────────────────────────── FASE 3 · 1 de 2 — el día en campo
{"id": "f3-campo", "fase": 3, "bloques": [
  {"t": "encabezado", "kicker": "Fase 3 · Equipo en campo · 1 de 2", "titulo": "Cada trabajo", "acento": "con fotos de antes y después.",
   "lead": "Su equipo ve su ruta del día en el celular y deja cada trabajo documentado. Las fotos sirven para el cliente, para cualquier reclamo y para su publicidad."},
  {"t": "flujo", "titulo": "Un día de trabajo",
   "items": [
     {"icono": "map", "titulo": "La ruta del día", "texto": "Cada persona ve sus trabajos en orden, con dirección y notas."},
     {"icono": "map-pin", "titulo": "Vamos en camino", "texto": "Con un toque, al cliente le llega el aviso de que ya van para allá."},
     {"icono": "camera", "titulo": "Antes y después", "texto": "Fotos desde el celular. Se guardan con fecha en el trabajo correcto."},
     {"icono": "check", "titulo": "Terminado", "texto": "Al marcarlo, sale el recibo (Fase 2) y la petición de reseña (Fase 4)."},
     {"icono": "user", "titulo": "Usted lo ve", "texto": "Todos los trabajos del día en una pantalla, con la última foto de cada uno."}]},
  {"t": "tarjetas", "cols": 3, "items": [
     {"icono": "wrench", "titulo": "Perfil de cada persona", "texto": "Sus trabajos, sus fotos y sus notas. No registra horas ni ubicación: solo el trabajo."},
     {"icono": "shield", "titulo": "Protección ante reclamos", "texto": "Si un cliente dice que algo no se limpió o se dañó, las fotos con fecha lo muestran."},
     {"icono": "folder", "titulo": "Archivo por cliente", "texto": "Cada casa con su historial de trabajos y fotos, con respaldo automático a un Drive de su compañía."}]},
]},
# ───────────────────────────── FASE 3 · 2 de 2 — cierre
{"id": "f3-cierre", "fase": 3, "bloques": [
  {"t": "encabezado", "kicker": "Fase 3 · Equipo en campo · 2 de 2", "titulo": "Fase 3,", "acento": "lo que incluye.",
   "lead": "Lleva el sistema de la oficina al campo: lo que pasa en cada casa queda escrito y con foto."},
  {"t": "cierre", "fase": 3, "precio_clave": "f3", "pagos": "50% al iniciar · 50% al terminar",
   "tiempo": "2 a 3 semanas. Se arma cuando la Fase 1 ya está funcionando.",
   "incluye": ["Ruta del día en el celular de cada persona",
               "Aviso \"vamos en camino\" al cliente",
               "Fotos de antes y después guardadas por trabajo",
               "Botón de terminado que dispara recibo y reseña",
               "Pantalla del día para usted",
               "Archivo por cliente con respaldo automático a un Drive de su compañía"]},
  NOTAS_FASE,
]},
# ───────────────────────────── FASE 4 · 1 de 2 — reseñas y clientes que regresan
{"id": "f4-regresan", "fase": 4, "bloques": [
  {"t": "encabezado", "kicker": "Fase 4 · Clientes que regresan y reseñas · 1 de 2", "titulo": "Cada trabajo terminado", "acento": "trae el siguiente.",
   "lead": "Reseñas, recomendaciones y la siguiente limpieza: un cliente contento es la fuente de trabajo más barata que existe."},
  {"t": "flujo", "titulo": "Después de terminar el trabajo",
   "items": [
     {"icono": "check", "titulo": "Trabajo terminado", "texto": "Su equipo lo marca desde el celular."},
     {"icono": "star", "titulo": "Reseña en Google", "texto": "Agradecimiento con el link directo para dejar reseña en su perfil de Google."},
     {"icono": "heart", "titulo": "Recomendación", "texto": "Se le invita a recomendarlo con un vecino o un familiar."},
     {"icono": "repeat", "titulo": "Siguiente limpieza", "texto": "A los 6 o 12 meses, según el servicio, le llega el recordatorio con un botón para agendar."}]},
  {"t": "tarjetas", "cols": 3, "items": [
     {"icono": "chart", "titulo": "Reporte cada lunes", "texto": "Llamadas, citas, cotizaciones, trabajos terminados, cobrado y pendiente, y quién de su equipo hizo qué."},
     {"icono": "clipboard", "titulo": "¿Cómo nos conoció?", "texto": "Al cliente nuevo se le pregunta una sola vez. Así se sabe qué trae trabajo: recomendación, Google o anuncios."},
     {"icono": "shield", "titulo": "Reseñas sin riesgo", "texto": "La petición le llega a todos los clientes, sin filtrar ni regalar nada a cambio, como pide Google."}]},
]},
# ───────────────────────────── FASE 4 · 2 de 2 — cierre
{"id": "f4-cierre", "fase": 4, "bloques": [
  {"t": "encabezado", "kicker": "Fase 4 · Clientes que regresan y reseñas · 2 de 2", "titulo": "Fase 4,", "acento": "lo que incluye.",
   "lead": "Usa los trabajos terminados de las fases anteriores para traer reseñas y trabajo repetido, sin salir a buscarlo."},
  {"t": "cierre", "fase": 4, "precio_clave": "f4", "pagos": "50% al iniciar · 50% al terminar",
   "tiempo": "1 a 2 semanas. Se arma cuando la Fase 1 ya está funcionando.",
   "incluye": ["Petición de reseña en Google al terminar cada trabajo",
               "Invitación a recomendar con vecinos y familiares",
               "Recordatorio de la siguiente limpieza a los 6 o 12 meses, con botón para agendar",
               "Reporte de cada lunes",
               "Encuesta \"¿cómo nos conoció?\""]},
  NOTAS_FASE,
]},
# ───────────────────────────── INVERSIÓN
{"id": "inversion", "fase": 0, "bloques": [
  {"t": "encabezado", "kicker": "Inversión", "titulo": "Usted elige,", "acento": "fase por fase.",
   "lead": "Cada fase se contrata aparte, con contrato firmado: 50% al iniciar y 50% al terminar. Se empieza por la Fase 1 y las demás se deciden después."},
  {"t": "inversion",
   "filas": [{"fase": 1, "titulo": "Fase 1 · Llamadas y oficina conectada", "desc": "Número, grabación, resúmenes, asistente, 4 cuentas, aviso de lead, portal de dirección y confirmaciones.", "precio_clave": "f1"},
             {"fase": 2, "titulo": "Fase 2 · Cotizaciones, recibos y cobro", "desc": "Cotización con seguimiento, recibos automáticos, pago con link y recordatorio de cobro.", "precio_clave": "f2"},
             {"fase": 3, "titulo": "Fase 3 · Equipo en campo", "desc": "Ruta del día, aviso de camino, fotos de antes y después, archivo por cliente con respaldo.", "precio_clave": "f3"},
             {"fase": 4, "titulo": "Fase 4 · Clientes que regresan y reseñas", "desc": "Reseñas en Google, recomendaciones, siguiente limpieza y reporte del lunes.", "precio_clave": "f4"}],
   "mensual": [{"titulo": "Mensualidad con asistente automático", "desc": "Grabación, transcripción y resúmenes, asistente cuando nadie contesta, portales, reportes, soporte y una mejora chica al mes.", "precio_clave": "mens_ia"},
               {"titulo": "Mensualidad sin asistente", "desc": "Todo lo anterior, sin el asistente automático.", "precio_clave": "mens_sin"}],
   "notas": ["La mensualidad no sube con las Fases 2, 3 y 4.",
             "Incluye un volumen normal de llamadas, textos y minutos del asistente. Se revisa con usted al primer mes; si el volumen sube mucho, el excedente se cobra al costo, sin ganancia.",
             "Su número y su información son suyos. Si un día se va, se lleva el número y una copia de sus datos.",
             "Todo trabajo inicia con contrato firmado."]},
]},
# ───────────────────────────── MEJORAS + CONTACTO
{"id": "mejoras", "fase": 0, "bloques": [
  {"t": "encabezado", "kicker": "Su lista de mejoras", "titulo": "¿Qué más", "acento": "le gustaría automatizar?",
   "lead": "Cada mes incluye una mejora chica. Aquí van algunas ideas; anote las suyas y las vamos sumando."},
  {"t": "mejoras", "lineas": 6, "ideas": [
     {"icono": "repeat", "titulo": "Planes de mantenimiento", "texto": "Clientes con plan fijo: limpieza cada 3, 6 o 12 meses, con visita agendada y cobro automático."},
     {"icono": "handshake", "titulo": "Cuentas comerciales", "texto": "Locales y oficinas con limpieza mensual y reporte con fotos para el dueño del negocio."},
     {"icono": "globe", "titulo": "Página para pedir cotización", "texto": "Cuando usted decida tener website, las cotizaciones entran directo a este mismo sistema."},
     {"icono": "rain", "titulo": "Avisos por temporada", "texto": "Antes de la temporada de lluvias o de polen, aviso a clientes anteriores para agendar a tiempo."}]},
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
        "Su línea principal: ¿es fija o celular, y a nombre de quién está?",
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
        "¿Tiene clientes comerciales con limpieza fija?"]},
     {"fase": 0, "titulo": "Programas que ya usa", "icono": "monitor", "preguntas": [
        "¿Ya tiene perfil de Google Business? ¿Quién lo maneja?",
        "¿Con qué programa factura o lleva la contabilidad?",
        "¿Usan WhatsApp Business o WhatsApp normal?"]}]},
]},
{"id": "reunion-notas", "fase": 0, "bloques": [
  {"t": "encabezado", "kicker": "Notas de su equipo", "titulo": "Lo que su equipo", "acento": "quiere sumar.",
   "lead": "Anote aquí lo que quieran agregar, quitar o personalizar en cualquier fase. Es su sistema: se arma a la medida de cómo trabajan."},
  {"t": "libreta", "lineas": 9,
   "pie": "Cuando nos regrese estas hojas con sus notas, le mandamos el presupuesto final.",
   "columnas": [{"signo": "+", "titulo": "Agregar"}, {"signo": "−", "titulo": "Quitar"}, {"icono": "pen", "titulo": "Personalizar"}]},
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
