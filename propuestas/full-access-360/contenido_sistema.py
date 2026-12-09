# Contenido del "Sistema por fases" para FULL ACCESS 360 EXTERIOR CLEANING (dueño: Erik) — 8-9 dic 2026, Claude Code.
# Base: sistema de Form & Function (Alberto) y formato del skill propuesta-automatizacion-fases (mismo modelo de bloques).
# v5 (9 dic): rearmado con lo que Tony platicó con Erik:
#   - No tiene sistema: todo vive en una LIBRETA. Ofrece mantenimiento por MEMBRESÍA (mensual / anual) y no sabe
#     cuántos mantenimientos hace al año, a quién le toca, quién va, a qué hora, ni cuánto le dejan las membresías.
#   - Sin recordatorios a él, a su equipo ni a los clientes.
#   - CAPTACIÓN EN LA CALLE: visita casas con paneles; el prospecto abre su perfil (QR) y deja su correo → le llega un
#     correo al momento (gancho: que abra el primero) → si no contrata ese día, le llegan promociones de seguimiento.
#   - Quiere un TABLERO: prospectos del día, correos enviados / por enviar, cerrados del día, mantenimientos que tocan,
#     quién va, ticket promedio y facturación por membresías → para saber cuándo contratar a otra persona.
#   - 4 usuarios (Erik + 3). Persona adicional = cobro extra mensual.
# Investigación en internet (9 dic): el negocio aparece como Full Access Power Wash / Full Access Solar Wash /
#   Full Access 360 Exterior Cleaning (Google, Yelp, Facebook, Nextdoor, MapQuest). CONFIRMAR CON ERIK antes de presentar.
# Bloques propios de los renderizadores de esta carpeta: "valor", "resuelve", "gana", "esquema", "tablero"; nota tono "resuelve".
# Los números de ejemplo están marcados como ejemplo. NUNCA mostrar un total sumado de la inversión (regla de la agencia).

# Precios de lista por fase (Tony ofrece el descuento en persona). Mensualidad fija para 4 usuarios.
PRECIOS = {"f1": 2500, "f2": 2500, "f3": 2000, "f4": 2500, "f5": 1500, "mens": 750, "extra": 50}

FASE_SOLO = {1: "Agenda central y equipo", 2: "Clientes y membresías", 3: "Captación y seguimiento por correo",
             4: "Agente y seguimiento de llamadas", 5: "Campo, cobro, reseñas y números"}

UI = {
    "idioma": "es",
    "archivo_hojas": "SISTEMA-FULL-ACCESS-360-HOJAS-2026-12",
    "archivo_presentacion": "SISTEMA-FULL-ACCESS-360-PRESENTACION-2026-12",
    "titulo_doc": "Sistema Full Access 360 — Propuesta por fases",
    "badge": "Propuesta por fases",
    "pie_izq": "Full Access 360 Exterior Cleaning — Sistema por fases · Diciembre 2026",
    "pie_der": "adsynciaagency@gmail.com",
    "pag": "Pág.",
    "fase_nombre": {0: "El sistema", **{k: f"Fase {k} · {v}" for k, v in FASE_SOLO.items()}},
    "fase_solo": FASE_SOLO,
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
   "texto": "Cada cliente, su membresía y su próximo servicio en una sola agenda para usted y su equipo. Los recordatorios salen solos, los prospectos reciben seguimiento y usted ve cuánto factura su negocio, sin depender de una libreta.",
   "para": "Preparado para **Erik** · **Full Access 360 Exterior Cleaning** · Lodi, Stockton, Galt y ciudades vecinas · Por José Antonio Torres, AdSync AI Agency",
   "chips": [{"texto": f"Fase {k} · {v}", "fase": k} for k, v in FASE_SOLO.items()]},
]},
# ───────────────────────────── DIAGNÓSTICO
{"id": "diagnostico", "fase": 0, "bloques": [
  {"t": "encabezado", "kicker": "Lo que vimos", "titulo": "Clientes fijos, buen trabajo", "acento": "y todo en una libreta.",
   "lead": "Limpieza de paneles solares, lavado de techos y malla contra palomas en Lodi, Stockton, Galt y las ciudades vecinas, con clientes de mantenimiento mensual y anual. El trabajo está; lo que falta es control."},
  {"t": "nota", "tono": "fase", "texto": "**Lo que usted necesita:** saber en un vistazo cuántos clientes tiene, a quién le toca mantenimiento, quién va y cuánto le dejan sus membresías. Y que los avisos salgan solos, sin que usted tenga que acordarse."},
  {"t": "encabezado", "kicker": "Dónde se va el tiempo", "titulo": "Cuatro fugas", "acento": "de tiempo y de dinero.",
   "lead": "Hoy todo pasa por su cabeza, su teléfono y su libreta. Así, el negocio solo crece hasta donde le alcanza la memoria."},
  {"t": "problemas", "items": [
     {"n": "01", "titulo": "Todo vive en una libreta", "texto": "Nombres, direcciones, paneles y fechas. Si la libreta no está a la mano, nadie sabe qué toca hoy ni a dónde ir."},
     {"n": "02", "titulo": "Membresías sin control", "texto": "No hay forma de ver cuántos mantenimientos hace al año, a quién le toca este mes ni cuánto le dejan las membresías."},
     {"n": "03", "titulo": "Nadie le avisa a nadie", "texto": "Ni al cliente que le toca servicio, ni al trabajador que va, ni a usted. Todo depende de que alguien se acuerde."},
     {"n": "04", "titulo": "Prospectos que se enfrían", "texto": "Casas que visita y le dicen \"luego le hablo\". Sin su correo y sin seguimiento, ese cliente se pierde."}],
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
     {"icono": "phone", "titulo": "Solo se agenda por teléfono", "texto": "No hay dónde pedir cotización ni dejar su correo. Si nadie contesta porque están arriba de un techo, el cliente sigue buscando."},
     {"icono": "chart", "titulo": "La competencia ya junta reseñas", "texto": "En Stockton hay compañías de limpieza de paneles con más de 20 reseñas de 5 estrellas. El cliente nuevo compara eso primero."}]},
  {"t": "nota", "tono": "resuelve", "texto": "**Lo bueno:** lo que hacen ya tiene clientes contentos; las reseñas hablan de buen trabajo con la malla y de llegar a tiempo. El sistema junta todo bajo un solo nombre, contesta cada llamada y le pide la reseña a cada cliente."},
]},
# ───────────────────────────── TEMPORADA (investigación de la industria, 9 dic 2026)
# Fuentes (extractos de búsqueda; verificar antes de citar en público):
#   NOAA normales 1991-2020 Lodi (CoCoRaHS CA-SJ-5): jun 0.13", jul 0.00", ago 0.02", sep 0.11".
#   J. Air & Waste Mgmt. Assoc. 2012: cosecha de almendra, de las mayores fuentes de PM10 del Valle de San Joaquín.
#   SCE Solar Maintenance Fact Sheet: limpiar "at least twice a year". NREL 2021: en el Valle Central conviene más de 1 vez al año.
#   Omnidian 2024 (4,669 sistemas en CA): en ago-sep 2024 áreas grandes perdieron más de 15%.
#   Manuales Qcells / Canadian Solar / Trina / First Solar: limpieza indebida (presión alta, cepillos, rascar) puede anular la garantía.
#   OJO: UC San Diego 2013 dice que en casas promedio limpiar rinde poco; el argumento es para casas cerca de campos, carreteras o con palomas.
{"id": "temporada", "fase": 0, "bloques": [
  {"t": "encabezado", "kicker": "Lo que dice la investigación", "titulo": "En el Valle Central,", "acento": "el polvo se junta más rápido.",
   "lead": "Datos públicos de compañías de luz, laboratorios y fabricantes que respaldan lo que usted vende: limpieza por temporada, con membresía."},
  {"t": "stats", "items": [
     ["0.00\u2033", "de lluvia en julio en Lodi. En verano, la lluvia no lava los paneles."],
     ["Ago–Oct", "cosecha de almendra: de las mayores fuentes de polvo del Valle."],
     ["2 veces", "al año: lo mínimo que recomienda Southern California Edison."],
     ["15%+", "menos energía en partes de California en agosto y septiembre de 2024, por suciedad."]],
   "fuente": "Fuentes: NOAA (lluvia normal en Lodi, 1991–2020) · Journal of the Air & Waste Management Association (2012) · Southern California Edison · NREL (2021) · Omnidian (2024)."},
  {"t": "tarjetas", "cols": 3, "items": [
     {"icono": "repeat", "titulo": "Membresía cada 6 meses", "texto": "Una limpieza después de la cosecha y otra en primavera, con su aviso automático a cada cliente."},
     {"icono": "calendar", "titulo": "Promociones por temporada", "texto": "Paneles de mayo a octubre, canaletas antes de las lluvias y techos en temporada de lluvias."},
     {"icono": "shield", "titulo": "Fotos que cuidan la garantía", "texto": "Varios fabricantes anulan la garantía si se limpia con presión alta o cepillos. Sus fotos con fecha muestran que se limpió bien."}]},
]},
# ───────────────────────────── EL VALOR
{"id": "valor", "fase": 0, "bloques": [
  {"t": "encabezado", "kicker": "El valor real", "titulo": "Lo que hoy le cuesta", "acento": "la libreta.",
   "lead": "Servicios de membresía que se pasan, casas visitadas que nadie vuelve a buscar y horas organizando. Aquí la cuenta con números redondos, y al lado el espacio para los suyos."},
  {"t": "valor", "titulo": "La cuenta, con números de ejemplo",
   "columnas": ["", "Ejemplo", "Sus números"],
   "filas": [["Horas a la semana organizando agenda, clientes y avisos", "6", ""],
             ["Horas que usted recupera al mes", "24", "", "resultado"],
             ["Servicios de membresía que se pasan sin agendar, al mes", "2", ""],
             ["Lo que deja un servicio en promedio", "$200", "$"],
             ["Lo que se deja de cobrar cada mes", "$400", "$", "resultado"],
             ["Casas visitadas a la semana que no contratan ese día", "15", ""],
             ["Si con seguimiento por correo contrata 1 de cada 10: clientes nuevos al mes", "6", ""],
             ["Trabajo nuevo cada mes", "$1,200", "$", "resultado"]],
   "pie": "Ejemplo con números redondos para mostrar la cuenta, no un resultado garantizado. Lo llenamos juntos con los números reales de su negocio."},
  {"t": "nota", "tono": "resuelve", "texto": "**La idea es simple:** que no se le escape ningún mantenimiento que ya vendió, que cada casa que visita reciba seguimiento y que usted recupere las horas que hoy se le van en organizar."},
]},
# ───────────────────────────── ESQUEMA
{"id": "esquema", "fase": 0, "bloques": [
  {"t": "encabezado", "kicker": "El esquema del sistema", "titulo": "Usted y tres trabajadores,", "acento": "una sola agenda.",
   "lead": "Todo lo que entra llega a la agenda central. De ahí, a cada quien le llega solo lo que le toca."},
  {"t": "esquema",
   "entradas_titulo": "Lo que entra",
   "entradas": [{"icono": "house", "fase": 3, "titulo": "Casas que visita", "texto": "El prospecto deja su correo con su código QR."},
                {"icono": "repeat", "fase": 2, "titulo": "Clientes con membresía", "texto": "El sistema sabe cuándo les toca."},
                {"icono": "phone-in", "fase": 4, "titulo": "Llamadas", "texto": "Contesta su equipo o el agente."},
                {"icono": "mail", "fase": 3, "titulo": "Correos y textos", "texto": "Todos en el historial del cliente."}],
   "centro": {"icono": "calendar", "fase": 1, "titulo": "La agenda central",
              "items": ["Clientes, direcciones y paneles", "A quién le toca mantenimiento", "Quién va y a qué hora",
                        "Prospectos y su seguimiento", "Cuánto factura al mes y al año"]},
   "salidas_titulo": "A quién le llega",
   "salidas": [{"icono": "chart", "fase": 5, "titulo": "Usted", "texto": "Su tablero con todos los números."},
               {"icono": "users", "fase": 1, "titulo": "Sus 3 trabajadores", "texto": "Cada quien ve su agenda del día."},
               {"icono": "bell", "fase": 2, "titulo": "El cliente", "texto": "Le avisa que le toca su servicio."},
               {"icono": "mail", "fase": 3, "titulo": "El prospecto", "texto": "Correo al momento y promociones."}],
   "pie": "4 cuentas: usted y tres trabajadores. Cada quien entra desde su celular con su propia cuenta."},
  {"t": "recorrido", "titulo": "De la puerta de su casa a cliente con membresía",
   "pasos": [{"texto": "Lo conoce en su casa", "fase": 3}, {"texto": "Escanea su QR", "fase": 3}, {"texto": "Le llega su correo", "fase": 3},
             {"texto": "Contrata su membresía", "fase": 2}, {"texto": "Queda en la agenda", "fase": 1}, {"texto": "Trabajo con fotos", "fase": 5},
             {"texto": "Reseña en Google", "fase": 5}, {"texto": "Le toca otra vez", "fase": 2}]},
]},
# ───────────────────────────── TABLERO
{"id": "tablero", "fase": 0, "bloques": [
  {"t": "encabezado", "kicker": "Su tablero", "titulo": "Su negocio en números,", "acento": "en una pantalla.",
   "lead": "Lo que hoy no sabe sin abrir la libreta, el sistema se lo cuenta solo. Así sabe cuándo le conviene contratar a otra persona."},
  {"t": "tablero", "titulo": "Tablero de Full Access 360 · esta semana",
   "grupos": [
     {"titulo": "En la calle", "fase": 3, "items": [["Casas visitadas hoy", "14"], ["Correos enviados", "11"], ["Los abrieron", "7"], ["Promociones programadas", "23"]]},
     {"titulo": "Ventas", "fase": 5, "items": [["Cerrados hoy", "2"], ["Cerrados este mes", "9"], ["Ticket promedio", "$210"], ["Por cobrar", "$640"]]},
     {"titulo": "Membresías", "fase": 2, "items": [["Clientes con membresía", "20"], ["Mantenimientos este mes", "9"], ["Sin trabajador asignado", "2"], ["Facturación al año", "$8,700"]]}],
   "pie": "Cada fase suma su parte al tablero: las membresías (Fase 2), la calle (Fase 3) y las ventas (Fase 5)."},
  {"t": "nota", "tono": "resuelve", "texto": "**Para crecer con números:** si los mantenimientos del mes ya no caben en la agenda de su equipo, el tablero se lo muestra antes de que un cliente se quede esperando."},
]},
# ───────────────────────────── PROBLEMA → SOLUCIÓN
{"id": "resuelve", "fase": 0, "bloques": [
  {"t": "encabezado", "kicker": "Cómo se resuelve", "titulo": "Cada fuga,", "acento": "con su fase.",
   "lead": "Cada fase cierra una fuga. Usted empieza por la agenda y las membresías, y suma las demás cuando quiera."},
  {"t": "resuelve", "filas": [
     {"fase": 1, "problema": "La libreta: nadie sabe qué toca hoy ni quién va.",
      "solucion": "Una sola agenda para usted y sus 3 trabajadores, con avisos a cada quien.",
      "resultado": "Usted sabe qué toca hoy sin preguntar."},
     {"fase": 2, "problema": "Membresías sin control y servicios que se pasan.",
      "solucion": "Cada cliente con su plan. El sistema le avisa cuando le toca y lo pone en la agenda.",
      "resultado": "Sabe cuánto le dejan sus membresías."},
     {"fase": 3, "problema": "Casas visitadas que nunca vuelven a saber de usted.",
      "solucion": "Su QR, un correo al momento y promociones de seguimiento hasta que contraten.",
      "resultado": "Cada visita sigue vendiendo."},
     {"fase": 4, "problema": "Llamadas que nadie contesta arriba del techo.",
      "solucion": "El agente contesta, toma los datos para cotizar y aparta la cita.",
      "resultado": "Ninguna llamada se va con otro."},
     {"fase": 5, "problema": "Cobros atrasados, pocas reseñas y sin números.",
      "solucion": "Fotos, recibo con link para pagar, reseña en Google y su tablero.",
      "resultado": "Cobra el mismo día y ve sus números."}]},
]},
# ───────────────────────────── FASE 1 · Agenda central y equipo
{"id": "f1-agenda", "fase": 1, "bloques": [
  {"t": "encabezado", "kicker": "Fase 1 · 1 de 3", "titulo": "Una sola agenda", "acento": "para todo su equipo.",
   "lead": "Usted y sus tres trabajadores, cada quien con su cuenta. Lo que se agenda en un lado lo ven todos los que deben verlo."},
  {"t": "nota", "tono": "resuelve", "texto": "**Resuelve:** no saber qué toca hoy, quién va, a dónde y a qué hora, sin tener que abrir la libreta ni llamar a nadie."},
  {"t": "maqueta", "titulo": "La agenda de hoy · jueves",
   "columnas": ["Hora", "Trabajo", "Quién va", "Estado"], "estado_col": 3,
   "filas": [["8:00 AM", "Membresía cada 3 meses · 24 paneles · Lodi", "Trabajador 1", "✓ Confirmada"],
             ["10:30 AM", "Lavado de techo (soft wash) · Stockton", "Trabajador 2", "✓ Confirmada"],
             ["1:00 PM", "Malla contra palomas · 18 paneles · Galt", "Trabajador 1", "⏳ Sin confirmar"],
             ["3:30 PM", "Estimado en sitio · casa de 2 pisos · Lodi", "Usted", "✓ Confirmada"]],
   "pie": "Cada trabajador ve solo sus trabajos. Usted ve los de todos."},
  {"t": "tarjetas", "cols": 3, "items": [
     {"icono": "bell", "titulo": "Avisos a su equipo", "texto": "La noche antes, cada trabajador recibe su ruta del día siguiente con direcciones y horarios."},
     {"icono": "mail", "titulo": "El cliente confirma solo", "texto": "Le llega su cita con dos botones: Confirmo / Cambiar. Nadie tiene que llamar para confirmar."},
     {"icono": "map", "titulo": "Días por zona", "texto": "Días apartados para Lodi, Stockton y Galt, para no cruzar la zona dos veces el mismo día."}]},
]},
{"id": "f1-direccion", "fase": 1, "bloques": [
  {"t": "encabezado", "kicker": "Fase 1 · 2 de 3", "titulo": "Su negocio completo,", "acento": "en su celular.",
   "lead": "Sin abrir la libreta ni preguntar: lo de hoy, lo de la semana y quién de su equipo hizo qué."},
  {"t": "tarjetas", "cols": 2, "items": [
     {"icono": "calendar", "titulo": "Hoy y la semana", "texto": "Cada trabajo con su estado: agendado, confirmado, terminado o cobrado."},
     {"icono": "users", "titulo": "Agenda por trabajador", "texto": "Qué tiene cada quien hoy y quién tiene espacio para un trabajo más."},
     {"icono": "bell", "titulo": "Avisos a usted", "texto": "Cita nueva, cliente que pidió cambio, trabajo sin confirmar y trabajo sin trabajador asignado."},
     {"icono": "message", "titulo": "Todo el historial del cliente", "texto": "Cada llamada, texto, correo y foto, en orden, en una sola pantalla."}]},
  {"t": "flujo", "titulo": "Un cambio de último momento",
   "items": [
     {"icono": "rain", "titulo": "Llueve o un trabajador falta", "texto": "Usted mueve el trabajo en la agenda, o se lo pasa a otro trabajador."},
     {"icono": "mail", "titulo": "Aviso al cliente", "texto": "Le llega el cambio y elige otra fecha con un toque."},
     {"icono": "users", "titulo": "Aviso al trabajador", "texto": "Su agenda se actualiza sola. Nadie tiene que llamar a nadie."}]},
  {"t": "nota", "tono": "resuelve", "texto": "**Lo que usted gana:** deja de ser la agenda del negocio. Puede estar arriba de un techo, de viaje o con su familia y saber qué está pasando."},
]},
{"id": "f1-cierre", "fase": 1, "bloques": [
  {"t": "encabezado", "kicker": "Fase 1 · 3 de 3", "titulo": "Fase 1,", "acento": "lo que usted recibe.",
   "lead": "Es la base de todo: las demás fases llenan esta misma agenda."},
  {"t": "gana", "items": ["Sabe qué toca hoy y quién va, sin abrir la libreta",
                          "Su equipo recibe su ruta la noche antes",
                          "Los clientes confirman sin que nadie llame"]},
  {"t": "cierre", "fase": 1, "precio_clave": "f1", "pagos": "50% al iniciar · 50% al terminar",
   "tiempo": "2 a 3 semanas.",
   "incluye": ["Agenda central para usted y 3 trabajadores (4 cuentas)",
               "La agenda de cada trabajador en su celular",
               "Ruta del día siguiente a cada trabajador",
               "Confirmación Confirmo / Cambiar y recordatorios al cliente",
               "Días por zona y cambios por lluvia",
               "Historial completo de cada cliente",
               "Capacitación a usted y a su equipo"]},
  NOTAS_FASE,
]},
# ───────────────────────────── FASE 2 · Clientes y membresías
{"id": "f2-clientes", "fase": 2, "bloques": [
  {"t": "encabezado", "kicker": "Fase 2 · 1 de 3", "titulo": "Todos sus clientes,", "acento": "fuera de la libreta.",
   "lead": "Cada cliente con su ficha: dirección, cuántos paneles tiene, su membresía, su último servicio y cuándo le toca el siguiente."},
  {"t": "nota", "tono": "resuelve", "texto": "**Resuelve:** no saber cuántos clientes tiene, cuántos mantenimientos hace al año ni a quién le toca este mes."},
  {"t": "maqueta", "titulo": "Sus clientes con membresía",
   "columnas": ["Cliente", "Membresía", "Le toca", "Quién va", "Estado"], "estado_col": 4,
   "filas": [["Bodega agrícola · Galt", "Cada 3 meses · 120 paneles", "mar 3", "Trabajador 1", "✓ Confirmada"],
             ["Sra. Martínez · Lodi", "Cada 6 meses · 24 paneles", "jue 12", "Trabajador 2", "✓ Confirmada"],
             ["Sr. Johnson · Stockton", "Anual · paneles + techo", "lun 16", "Trabajador 3", "⏳ Sin confirmar"],
             ["Familia Ramírez · Lodi", "Cada 6 meses · 30 paneles", "vie 20", "Sin asignar", "• Por agendar"]],
   "pie": "Se cargan sus clientes de la libreta una sola vez. De ahí en adelante, el sistema lleva la cuenta."},
]},
{"id": "f2-membresias", "fase": 2, "bloques": [
  {"t": "encabezado", "kicker": "Fase 2 · 2 de 3", "titulo": "Las membresías", "acento": "se agendan y se avisan solas.",
   "lead": "El sistema sabe cuándo le toca a cada cliente, le avisa, lo pone en la agenda del trabajador de esa zona y le cuenta a usted cuánto factura."},
  {"t": "flujo", "titulo": "Cada vez que a un cliente le toca su mantenimiento",
   "items": [
     {"icono": "repeat", "titulo": "Se registra la membresía", "texto": "Mensual, cada 3 meses, cada 6 o anual, con su servicio y su precio."},
     {"icono": "bell", "titulo": "Aviso al cliente", "texto": "Días antes le llega: \"Le toca su limpieza, ¿le queda el jueves?\""},
     {"icono": "check", "titulo": "Confirma con un toque", "texto": "O pide otro día. Si no contesta, se le vuelve a escribir y a usted le llega el aviso."},
     {"icono": "calendar-plus", "titulo": "Cae en la agenda", "texto": "Con el trabajador de esa zona, su hora y su dirección. Nadie lo agendó a mano."}]},
  {"t": "maqueta", "titulo": "Lo que facturan sus membresías · 20 clientes",
   "columnas": ["Membresía", "Clientes", "Servicios al año", "Precio", "Al año"],
   "filas": [["Cada 3 meses", "4", "16", "$200", "$3,200"],
             ["Cada 6 meses", "10", "20", "$200", "$4,000"],
             ["Anual", "6", "6", "$250", "$1,500"]],
   "total": ["20 clientes con membresía", "20", "42", "", "$8,700"],
   "pie": "Precios redondos de ejemplo. El tablero lo calcula solo, con sus precios y sus clientes reales."},
]},
{"id": "f2-cierre", "fase": 2, "bloques": [
  {"t": "encabezado", "kicker": "Fase 2 · 3 de 3", "titulo": "Fase 2,", "acento": "lo que usted recibe.",
   "lead": "Sus membresías son su ingreso más seguro. Aquí ninguna se queda sin su servicio."},
  {"t": "gana", "items": ["Ningún mantenimiento se pasa de fecha",
                          "Sabe cuánto factura por membresías al mes y al año",
                          "Ya no tiene que acordarse de a quién le toca"]},
  {"t": "cierre", "fase": 2, "precio_clave": "f2", "pagos": "50% al iniciar · 50% al terminar",
   "tiempo": "2 a 3 semanas, junto con la Fase 1.",
   "incluye": ["Ficha de cada cliente: dirección, paneles, membresía, fotos e historial",
               "Carga de los clientes de su libreta al sistema",
               "Membresías mensual, cada 3, 6 o 12 meses, con su precio",
               "Aviso al cliente antes de su fecha, para confirmar",
               "Segundo mensaje y aviso a usted si no confirma",
               "La cita cae en la agenda del trabajador de la zona",
               "Cuántos mantenimientos y cuánto factura por membresías"]},
  NOTAS_FASE,
]},
# ───────────────────────────── FASE 3 · Captación y seguimiento por correo
{"id": "f3-captacion", "fase": 3, "bloques": [
  {"t": "encabezado", "kicker": "Fase 3 · 1 de 3", "titulo": "Cada casa que visita", "acento": "sigue vendiendo.",
   "lead": "Usted ve una casa con paneles, platica con el dueño y le enseña su código QR. Con que deje su correo, el sistema hace el resto."},
  {"t": "nota", "tono": "resuelve", "texto": "**Resuelve:** el \"luego le hablo\". Hoy, si el cliente no contrata ese día, no vuelve a saber de usted."},
  {"t": "flujo", "titulo": "Lo que pasa después de tocar la puerta",
   "items": [
     {"icono": "house", "titulo": "Le enseña su QR", "texto": "Desde su celular o una tarjeta. El cliente abre su página con fotos de sus trabajos."},
     {"icono": "user", "titulo": "Deja su correo", "texto": "Nombre, correo y cuántos paneles tiene. Toma 20 segundos.",
      "alt": {"icono": "pen", "titulo": "Usted lo registra", "texto": "Desde su celular, si el cliente prefiere."}},
     {"icono": "mail", "titulo": "Su correo, al momento", "texto": "\"Gracias por su tiempo\": quiénes son, fotos de antes y después y la promoción del día."},
     {"icono": "repeat", "titulo": "Promociones de seguimiento", "texto": "Si no contrata, le llegan a los 3, 10 y 30 días, y por temporada."},
     {"icono": "calendar-plus", "titulo": "Contrata", "texto": "Elige su fecha y cae en la agenda. Las promociones se detienen solas."}],
   "pie": "El primer correo llega mientras usted sigue ahí: el cliente lo abre frente a usted."},
]},
{"id": "f3-seguimiento", "fase": 3, "bloques": [
  {"t": "encabezado", "kicker": "Fase 3 · 2 de 3", "titulo": "Sus prospectos,", "acento": "con nombre y fecha.",
   "lead": "Cuántas casas visitó, a quién ya le llegó el correo, quién lo abrió, qué promoción sigue y quién ya contrató."},
  {"t": "maqueta", "titulo": "Prospectos de la semana",
   "columnas": ["Prospecto", "Visitado", "Correo", "Siguiente", "Estado"], "estado_col": 4,
   "filas": [["Casa Gómez · Lodi · 20 paneles", "lun 9", "Abierto", "Promoción · jue 12", "⏳ En seguimiento"],
             ["Casa Lee · Stockton · 32 paneles", "lun 9", "Abierto", "—", "✓ Contrató"],
             ["Casa Ortiz · Galt · 16 paneles", "mar 10", "Sin abrir", "Recordatorio · vie 13", "⏳ En seguimiento"],
             ["Casa Brown · Lodi · 24 paneles", "mar 10", "Abierto", "Promoción · 30 días", "• Lo pensará"]],
   "pie": "Cada casa con su historia. Usted ve quién está caliente para llamarle."},
  {"t": "tarjetas", "cols": 3, "items": [
     {"icono": "globe", "titulo": "Su página con QR", "texto": "Una página sencilla con su logo, sus servicios, fotos de sus trabajos y el botón para dejar el correo."},
     {"icono": "mail", "titulo": "Correos a su nombre", "texto": "Salen con el nombre de Full Access 360, con sus fotos y sus promociones. Cada correo trae cómo darse de baja, como pide la ley."},
     {"icono": "chart", "titulo": "Cuánto le dejan sus visitas", "texto": "Casas visitadas, correos abiertos y cuántas terminaron en cliente, por día y por semana."}]},
]},
{"id": "f3-cierre", "fase": 3, "bloques": [
  {"t": "encabezado", "kicker": "Fase 3 · 3 de 3", "titulo": "Fase 3,", "acento": "lo que usted recibe.",
   "lead": "Su trabajo en la calle ya no se pierde: cada visita queda registrada y con seguimiento."},
  {"t": "gana", "items": ["Cada casa que visita recibe seguimiento",
                          "Sabe cuántas visitas terminan en cliente",
                          "Promociones que salen solas, por temporada"]},
  {"t": "cierre", "fase": 3, "precio_clave": "f3", "pagos": "50% al iniciar · 50% al terminar",
   "tiempo": "2 a 3 semanas.",
   "incluye": ["Página sencilla con su información y su código QR",
               "Registro del prospecto en 20 segundos desde el celular",
               "Correo de bienvenida al momento, con sus fotos",
               "Promociones de seguimiento a los 3, 10 y 30 días",
               "Promociones por temporada a prospectos y clientes",
               "Lista de prospectos con su estado",
               "Cuántas visitas, correos abiertos y cierres por día"]},
  NOTAS_FASE,
]},
# ───────────────────────────── FASE 4 · Agente y seguimiento de llamadas
{"id": "f4-agente", "fase": 4, "bloques": [
  {"t": "encabezado", "kicker": "Fase 4 · 1 de 3", "titulo": "Su teléfono", "acento": "siempre contesta.",
   "lead": "Su mismo número. Si usted o su equipo están arriba de un techo, contesta el agente de llamadas y deja la cita en la agenda."},
  {"t": "nota", "tono": "resuelve", "texto": "**Resuelve:** llamadas que no se pueden contestar porque están trabajando en un techo, de noche o en fin de semana."},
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
{"id": "f4-seguimiento", "fase": 4, "bloques": [
  {"t": "encabezado", "kicker": "Fase 4 · 2 de 3", "titulo": "Ninguna llamada", "acento": "se queda sin seguimiento.",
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
{"id": "f4-cierre", "fase": 4, "bloques": [
  {"t": "encabezado", "kicker": "Fase 4 · 3 de 3", "titulo": "Fase 4,", "acento": "lo que usted recibe.",
   "lead": "Las llamadas llenan la misma agenda, sin que nadie tenga que pasarlas a mano."},
  {"t": "gana", "items": ["Ninguna llamada se queda sin respuesta",
                          "Clientes nuevos listos para cotizar",
                          "Cada llamada pendiente tiene responsable y fecha"]},
  {"t": "cierre", "fase": 4, "precio_clave": "f4", "pagos": "50% al iniciar · 50% al terminar",
   "tiempo": "3 a 4 semanas. Pasar el número y aprobar los textos toma de 2 a 4.",
   "incluye": ["Agente de llamadas que contesta y agenda, en inglés y español",
               "El agente pide lo necesario para cotizar: paneles, pisos y foto",
               "Cada llamada grabada, escrita y con resumen",
               "Quién contestó cada llamada y en qué quedó",
               "Texto automático cuando una llamada no se contesta",
               "Lista de llamadas por regresar, con aviso a usted",
               "Cotización con seguimiento a los 2, 5 y 10 días"]},
  NOTAS_FASE,
]},
# ───────────────────────────── FASE 5 · Campo, cobro, reseñas y números
{"id": "f5-campo", "fase": 5, "bloques": [
  {"t": "encabezado", "kicker": "Fase 5 · 1 de 2", "titulo": "Trabajo terminado,", "acento": "cobrado y con reseña.",
   "lead": "Su trabajador marca el trabajo como terminado desde el celular. Lo demás sale solo, y cada trabajo suma en su tablero."},
  {"t": "nota", "tono": "resuelve", "texto": "**Resuelve:** cobros que se atrasan, recibos a mano, pocas reseñas en Google y no tener pruebas si un cliente reclama."},
  {"t": "flujo", "titulo": "Del trabajo al pago y a la reseña",
   "items": [
     {"icono": "map-pin", "titulo": "Vamos en camino", "texto": "Con un toque, al cliente le llega el aviso de que ya van para allá."},
     {"icono": "camera", "titulo": "Antes y después", "texto": "Fotos con fecha en el trabajo correcto. Si ven nidos o palomas bajo los paneles, queda anotado para ofrecer la malla."},
     {"icono": "file-plus", "titulo": "Recibo con link para pagar", "texto": "Con su logo y el monto. El cliente paga con tarjeta desde su celular."},
     {"icono": "star", "titulo": "Reseña en Google", "texto": "Un agradecimiento con el link directo a su perfil de Google, siempre el mismo."}]},
  {"t": "tarjetas", "cols": 3, "items": [
     {"icono": "shield", "titulo": "Fotos que lo protegen", "texto": "Si un cliente dice que algo no se limpió o se dañó, las fotos con fecha lo muestran."},
     {"icono": "chart", "titulo": "Su tablero y el reporte del lunes", "texto": "Trabajos, cobrado y pendiente, ticket promedio, membresías, prospectos y quién de su equipo hizo qué."},
     {"icono": "star", "titulo": "Reseñas sin riesgo", "texto": "Se le pide a todos los clientes, sin regalar nada a cambio, como pide Google."}]},
]},
{"id": "f5-cierre", "fase": 5, "bloques": [
  {"t": "encabezado", "kicker": "Fase 5 · 2 de 2", "titulo": "Fase 5,", "acento": "lo que usted recibe.",
   "lead": "Cierra el círculo: cada trabajo termina cobrado, con fotos, con reseña y contado en su tablero."},
  {"t": "gana", "items": ["Cobra el mismo día que termina el trabajo",
                          "Sus reseñas juntas en un solo perfil de Google",
                          "Sus números a la vista para decidir cuándo crecer"]},
  {"t": "cierre", "fase": 5, "precio_clave": "f5", "pagos": "50% al iniciar · 50% al terminar",
   "tiempo": "2 a 3 semanas, después de la Fase 1.",
   "incluye": ["Aviso \"vamos en camino\" al cliente",
               "Fotos de antes y después guardadas por trabajo",
               "Aviso de nidos o palomas para ofrecer la malla",
               "Recibo automático con link para pagar (Square o Stripe)",
               "Petición de reseña en Google al terminar",
               "Tablero: ventas, ticket promedio, membresías y prospectos",
               "Reporte de cada lunes"]},
  NOTAS_FASE,
]},
# ───────────────────────────── INVERSIÓN
{"id": "inversion", "fase": 0, "bloques": [
  {"t": "encabezado", "kicker": "Inversión", "titulo": "Usted elige,", "acento": "fase por fase.",
   "lead": "Cada fase se contrata aparte, con contrato firmado: 50% al iniciar y 50% al terminar. Se recomienda empezar por la agenda y las membresías."},
  {"t": "inversion",
   "filas": [{"fase": k, "titulo": f"Fase {k} · {FASE_SOLO[k]}", "desc": d, "precio_clave": f"f{k}"} for k, d in [
              (1, "Una sola agenda para usted y 3 trabajadores, rutas, confirmaciones y recordatorios."),
              (2, "Cada cliente con su membresía, avisos de mantenimiento y lo que facturan sus membresías."),
              (3, "Su página con QR, correo al momento y promociones de seguimiento a cada casa que visita."),
              (4, "Agente que contesta y agenda, llamadas por escrito y seguimiento de cada llamada."),
              (5, "Fotos, recibo con link para pagar, reseñas en Google, tablero y reporte del lunes.")]],
   "mensual": [{"titulo": "Mensualidad", "desc": "Todo el sistema funcionando para 4 personas: agenda, membresías, correos, agente de llamadas, avisos, tablero, soporte y una mejora chica al mes.", "precio_clave": "mens"}],
   "notas": [f"Incluye 4 usuarios: usted y 3 trabajadores. Cada persona adicional: ${PRECIOS['extra']} al mes.",
             "La mensualidad no sube cuando agrega más fases.",
             "Incluye un volumen normal de llamadas, minutos del agente, correos y mensajes. Se revisa con usted al primer mes; si sube mucho, lo extra se cobra al costo, sin ganancia.",
             "Su número y su información son suyos. Si un día se va, se lleva el número y una copia de sus datos.",
             "Todo trabajo inicia con contrato firmado."]},
]},
# ───────────────────────────── MEJORAS + CONTACTO
{"id": "mejoras", "fase": 0, "bloques": [
  {"t": "encabezado", "kicker": "Su lista de mejoras", "titulo": "Lo que podemos", "acento": "sumar después.",
   "lead": "Cada mes incluye una mejora chica. Aquí van algunas ideas; anote las suyas y las vamos sumando."},
  {"t": "mejoras", "lineas": 6, "ideas": [
     {"icono": "repeat", "titulo": "Cobro automático de la membresía", "texto": "Sus clientes pagan solos en cada servicio, con su tarjeta guardada."},
     {"icono": "handshake", "titulo": "Cuentas de negocios", "texto": "Bodegas, ranchos y oficinas con reporte de fotos para el encargado después de cada servicio."},
     {"icono": "globe", "titulo": "Website completo", "texto": "Cuando usted decida, la página del QR crece a un website con cotización en línea, conectado a esta misma agenda."},
     {"icono": "rain", "titulo": "Avisos por temporada", "texto": "Antes del verano y después de la cosecha, aviso a clientes y prospectos para agendar a tiempo."}]},
  {"t": "contacto", "titulo": "Cualquier duda, aquí estamos.", "sub": "Tony maneja cada cuenta directamente.",
   "nombre": "José Antonio Torres", "tel": "(209) 850-5872", "correo": "adsynciaagency@gmail.com"},
]},
# ───────────────────────────── PREGUNTAS Y NOTAS (van al final)
{"id": "reunion-preguntas-1", "fase": 0, "bloques": [
  {"t": "encabezado", "kicker": "Para arrancar · 1 de 2", "titulo": "Unas preguntas", "acento": "para su equipo.",
   "lead": "Con sus respuestas ajustamos el sistema a la medida de su compañía. En cada fase marque si la necesita."},
  {"t": "preguntas", "decide": "¿La necesita?", "opciones": ["Sí", "No", "Tal vez"], "grupos": [
     {"fase": 1, "decide": True, "preguntas": [
        "¿Quiénes son sus 3 trabajadores y en qué zona trabaja cada uno?",
        "¿Cuántos trabajos hacen en un día normal?",
        "¿A qué hora quiere que su equipo reciba la ruta del día siguiente?"]},
     {"fase": 2, "decide": True, "preguntas": [
        "¿Cuántos clientes tiene en la libreta y cuántos con membresía?",
        "¿Qué membresías ofrece hoy y a qué precio?",
        "¿Cuántos días antes quiere que se le avise al cliente?"]},
     {"fase": 3, "decide": True, "preguntas": [
        "¿Cuántas casas visita en una semana normal?",
        "¿Qué promoción le gustaría ofrecer en el primer correo?",
        "¿Tiene fotos de antes y después que podamos usar?"]}]},
]},
{"id": "reunion-preguntas-2", "fase": 0, "bloques": [
  {"t": "encabezado", "kicker": "Para arrancar · 2 de 2", "titulo": "Llamadas, cobros", "acento": "y programas.",
   "lead": "Lo que nos ayuda a conectar su sistema con lo que ya usa."},
  {"t": "preguntas", "decide": "¿La necesita?", "opciones": ["Sí", "No", "Tal vez"], "grupos": [
     {"fase": 4, "decide": True, "preguntas": [
        "¿Cuántas llamadas entran en un día normal, y en temporada alta?",
        "Su número principal: ¿es fijo o celular, y a nombre de quién está?",
        "¿Cuál de sus nombres usaremos: Full Access 360 Exterior Cleaning?"]},
     {"fase": 5, "decide": True, "preguntas": [
        "¿Cómo cobra hoy: efectivo, Zelle, tarjeta o cheque?",
        "¿Tiene cuenta de Square o Stripe?",
        "¿Quién maneja hoy su perfil de Google?"]},
     {"fase": 0, "titulo": "Su contacto", "icono": "user", "preguntas": [
        "¿Quién será el contacto para armar el sistema?",
        "¿Qué correo usa el negocio: Gmail normal o con su propio dominio?"]}]},
]},
{"id": "reunion-notas", "fase": 0, "bloques": [
  {"t": "encabezado", "kicker": "Notas de su equipo", "titulo": "Lo que su equipo", "acento": "quiere sumar.",
   "lead": "Anote aquí lo que quieran agregar, quitar o cambiar en cualquier fase. Es su sistema: se arma a la medida de cómo trabajan."},
  {"t": "libreta", "lineas": 9,
   "pie": "Con estas notas ajustamos el sistema antes de empezar.",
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
