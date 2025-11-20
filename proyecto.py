#Angie De Los Rios - Julian Rojas
#Asistente IA para servicio al cliente de Bancolombia

# Importa el módulo tkinter con el alias tk para crear la interfaz gráfica
import tkinter as tk
# Importa el módulo random para poder elegir respuestas aleatorias si se desea
import random

# Crea una lista vacía donde se irán guardando los mensajes del chat
historial = []

# ---------------- LÓGICA DEL CHATBOT ----------------
# Define una función que arma un texto con las opciones principales del asistente
def construir_mensaje_opciones():
    # Crea una lista con las diferentes opciones que el asistente puede atender
    opciones = [
        "Consultar horarios de atención",
        "Información sobre tarjetas",
        "Consultar saldo",
        "Dudas sobre seguridad de datos",
        "Problemas con la app o la página",
        "Transferencias y Nequi",
        "Recuperar clave",
        "Cuotas y tarifas",
        "Cajero no entregó dinero",
        "Duplicados o dobles cobros",
        "Extractos y certificados",
        "Abrir una cuenta",
        "Préstamos y créditos",
        "Hablar con asesor humano"
    ]
    # Inicia el mensaje que se mostrará al usuario
    mensaje = "Puedo ayudarte con:\n"
    # Define un índice para recorrer la lista con un ciclo while
    i = 0
    # Recorre la lista de opciones mientras el índice sea menor que la cantidad de elementos
    while i < len(opciones):
        # Añade cada opción al mensaje seguida de un salto de línea
        mensaje = mensaje + "- " + opciones[i] + "\n"
        # Aumenta el índice en uno para pasar a la siguiente opción
        i = i + 1
    # Devuelve el mensaje completo con todas las opciones
    return mensaje


# Define la función principal que genera la respuesta del bot
def obtener_respuesta_bot(texto_usuario):
    # Convierte el texto del usuario a minúsculas para poder comparar palabras sin errores por mayúsculas
    texto = texto_usuario.lower()

    # Usa un bloque try para atrapar cualquier error que pudiera ocurrir
    try:

        # --- SALUDO ---
        # Si el usuario escribe palabras que indican saludo, se responde con un mensaje de bienvenida
        if "hola" in texto or "buenas" in texto:
            # Crea la respuesta de saludo explicando que es un asistente automatizado
            respuesta = (
                "Hola, soy el asistente virtual de Bancolombia.\n"
                "Soy un sistema automatizado diseñado para ser claro y transparente.\n"
                "No tengo acceso a tus productos reales.\n\n"
                + construir_mensaje_opciones()
            )

        # --- HORARIOS ---
        # Si el mensaje contiene la palabra horario u horarios, se responde sobre horarios de atención
        elif "horario" in texto or "horarios" in texto:
            respuesta = (
                "Los horarios de atención dependen de cada oficina.\n"
                "Generalmente, atienden en días hábiles en horario laboral.\n"
                "Para ver el horario exacto, revisa la app o la página oficial de Bancolombia."
            )

        # --- TARJETAS ---
        # Si el mensaje menciona tarjetas, se da información básica de productos de tarjeta
        elif "tarjeta" in texto:
            respuesta = (
                "Información básica sobre tarjetas Bancolombia:\n\n"
                "• Tarjeta Débito: compras y retiros según el saldo disponible.\n"
                "• Tarjeta Crédito: permite compras a una o varias cuotas.\n"
                "• Todo se administra desde la app Bancolombia.\n\n"
                "Para tasas, beneficios o cupos, revisa los canales oficiales.\n"
                "Esta IA no accede a tus productos reales."
            )

        # --- BLOQUEAR TARJETA ---
        # Si el usuario habla de bloquear tarjeta o de pérdida de tarjeta, se indican los pasos de bloqueo
        elif "bloquear" in texto or "perdi mi tarjeta" in texto or "perdí mi tarjeta" in texto:
            respuesta = (
                "Si perdiste tu tarjeta, puedes bloquearla así:\n\n"
                "1. Abre la app Bancolombia → Tarjetas → Bloquear.\n"
                "2. O llama a las líneas oficiales 24/7.\n\n"
                "Por seguridad, nunca compartas números completos de tarjeta aquí."
            )

        # --- CONSULTAR SALDO ---
        # Si el mensaje incluye la palabra saldo, se indican los canales para consultar saldos reales
        elif "saldo" in texto:
            respuesta = (
                "Para consultar tu saldo real, usa estos canales seguros:\n\n"
                "- App Bancolombia.\n"
                "- Sucursal Virtual Personas.\n"
                "- Cajeros automáticos.\n\n"
                "Esta IA no tiene acceso a tus cuentas reales."
            )

        # --- PRIVACIDAD ---
        # Si se mencionan datos, privacidad o seguridad, se responde sobre el manejo de información
        elif "datos" in texto or "privacidad" in texto or "seguridad" in texto:
            respuesta = (
                "Sobre tus datos:\n\n"
                "• No compartas claves, códigos SMS ni datos sensibles.\n"
                "• Bancolombia protege tu información según la ley de datos personales.\n"
                "• Esta IA no guarda ni accede a tu información real.\n\n"
                "Estoy aquí para guiarte de forma segura."
            )

        # --- TRANSFERENCIAS Y NEQUI ---
        # Si el usuario pregunta por transferencias o menciona Nequi, se explica cómo hacerlo
        elif "transferencia" in texto or "transferir" in texto or "nequi" in texto:
            respuesta = (
                "Para hacer transferencias:\n\n"
                "• App Bancolombia → Transferir → Elige destino.\n"
                "• A Nequi: usa el número de celular registrado.\n\n"
                "Verifica siempre los datos antes de confirmar.\n"
                "Esta IA no realiza operaciones reales."
            )

        # --- RECUPERAR CLAVE ---
        # Si se habla de clave o contraseña olvidada, se indican pasos para recuperarla
        elif "clave" in texto or "contraseña" in texto or "contrasena" in texto or "olvid" in texto:
            respuesta = (
                "Si olvidaste tu clave:\n\n"
                "1. Abre la app Bancolombia.\n"
                "2. Toca '¿Olvidaste tu clave?'.\n"
                "3. Sigue los pasos de verificación.\n\n"
                "Nunca compartas códigos SMS ni tu clave personal en un chat."
            )

        # --- CUOTAS Y TARIFAS ---
        # Si el usuario menciona cuotas, manejo, tarifas o costos, se explica de forma general
        elif "cuota" in texto or "manejo" in texto or "tarifa" in texto or "costo" in texto:
            respuesta = (
                "Las tarifas varían según el producto.\n\n"
                "• Cuentas: algunas tienen cuota de manejo.\n"
                "• Tarjetas de crédito: pueden tener cuota anual o mensual.\n\n"
                "Consulta tarifas actualizadas en la página oficial."
            )

        # --- BLOQUEO PREVENTIVO / SEGURIDAD ---
        # Si se menciona bloqueo de cuenta o restricción, se explica que puede ser por seguridad
        elif "bloqueo" in texto or "bloquearon" in texto or "restringida" in texto:
            respuesta = (
                "Si ves un bloqueo preventivo, puede ser por seguridad.\n\n"
                "Lo mejor es revisar en la app si tienes alertas pendientes "
                "o comunicarte con las líneas oficiales de Bancolombia."
            )

        # --- CÓDIGO SMS / OTP ---
        # Si se menciona un código, sms u otp, se explican pasos cuando no llega el mensaje
        elif "sms" in texto or "codigo" in texto or "código" in texto or "otp" in texto:
            respuesta = (
                "Si el código SMS no llega:\n\n"
                "• Asegúrate de tener buena señal.\n"
                "• Reinicia tu teléfono.\n"
                "• Pide un nuevo código.\n\n"
                "Si continúa el problema, comunícate con tu operador o con las líneas del banco."
            )

        # --- CAJERO NO ENTREGA DINERO ---
        # Si se menciona un cajero y dinero o retiro, se explica qué hacer si no sale el efectivo
        elif "cajero" in texto and ("dinero" in texto or "retiro" in texto or "plata" in texto):
            respuesta = (
                "Si el cajero no entregó el dinero:\n\n"
                "1. Ve a la app → 'Ayuda' → 'Reportar transacción'.\n"
                "2. O comunícate con las líneas oficiales.\n\n"
                "Estas revisiones pueden tardar algunos días."
            )

        # --- COBRO DUPLICADO ---
        # Si se menciona un cobro doble o duplicado, se orienta sobre el procedimiento
        elif "doble" in texto or "duplicado" in texto or "error en transacción" in texto:
            respuesta = (
                "Si ves un cobro doble:\n\n"
                "• Muchas veces se corrige automáticamente.\n"
                "• Si persiste varias horas, repórtalo desde la app.\n\n"
                "Esta IA no accede a tus movimientos reales."
            )

        # --- EXTRACTOS / CERTIFICADOS ---
        # Si el usuario pide extractos o certificados, se indica cómo descargarlos
        elif "extracto" in texto or "certificado" in texto:
            respuesta = (
                "Puedes descargar extractos y certificados así:\n\n"
                "• App Bancolombia → Documentos.\n\n"
                "Esta IA no genera documentos reales."
            )

        # --- ABRIR CUENTA ---
        # Si se menciona abrir cuenta, se explica el proceso básico
        elif "abrir cuenta" in texto or "quiero una cuenta" in texto:
            respuesta = (
                "Para abrir una cuenta puedes hacerlo desde la app:\n\n"
                "• Presentar tu documento.\n"
                "• Completar datos básicos.\n\n"
                "También puedes hacerlo en una oficina."
            )

        # --- PRÉSTAMOS / CRÉDITOS ---
        # Si el texto habla de préstamos o créditos, se explican tipos generales
        elif "prestamo" in texto or "préstamo" in texto or "credito" in texto or "crédito" in texto:
            respuesta = (
                "Sobre créditos Bancolombia:\n\n"
                "• Libre inversión.\n"
                "• Vehículo.\n"
                "• Vivienda.\n\n"
                "Para saber si eres apto o consultar tasas, revisa la app o página oficial."
            )

        # --- ASESOR HUMANO ---
        # Si se pide hablar con asesor o con humano, se explica cómo hacerlo
        elif "asesor" in texto or "humano" in texto:
            respuesta = (
                "Puedo darte orientación básica, pero si necesitas ayuda personalizada:\n\n"
                "• Llama a las líneas oficiales de Bancolombia.\n"
                "• Usa la opción 'Contáctanos' en la app.\n"
                "• O acércate a una oficina.\n\n"
                "Esta IA deja claro cuando es necesario un asesor real."
            )

        # --- PROBLEMAS CON LA APP ---
        # Si se mencionan problemas con la app o la página, se dan pasos de solución básica
        elif "app" in texto or "aplicación" in texto or "pagina" in texto:
            respuesta = (
                "Si la app o la página presentan fallas:\n\n"
                "• Revisa tu conexión.\n"
                "• Cierra y vuelve a abrir la app.\n"
                "• Actualízala.\n\n"
                "Si continúa, comunícate con soporte del banco."
            )

        # --- PQRS ---
        # Si el usuario habla de queja, reclamo o PQR, se indica usar los canales formales
        elif "queja" in texto or "reclamo" in texto or "pqr" in texto:
            respuesta = (
                "Para registrar una queja o reclamo formal:\n\n"
                "• Usa el canal PQRS en la app o página oficial.\n"
                "• O comunícate con un asesor.\n\n"
                "Esta IA solo orienta, no registra solicitudes reales."
            )

        # --- DESPEDIDAS ---
        # Si el usuario agradece o indica que ya terminó, se responde con un cierre amable
        elif "gracias" in texto or "listo" in texto or "eso era" in texto:
            respuesta = (
                "Con gusto 😊\n"
                "Estoy aquí para orientarte de forma clara y segura.\n"
                "Si necesitas algo más, solo escríbeme."
            )

        # --- RESPUESTA POR DEFECTO ---
        # Si ninguna condición anterior coincide, se muestra un mensaje genérico y las opciones
        else:
            respuesta = (
                "No entendí completamente tu mensaje, pero puedo ayudarte con:\n\n"
                + construir_mensaje_opciones() +
                "\nEsta IA no maneja datos reales ni reemplaza los canales oficiales."
            )

    # Si ocurre cualquier error dentro del bloque try, se responde con este mensaje
    except Exception:
        respuesta = (
            "Ocurrió un error procesando tu mensaje.\n"
            "Inténtalo de nuevo o usa los canales oficiales de Bancolombia."
        )

    # Devuelve la respuesta final generada
    return respuesta


# ---------------- FUNCIONES DE INTERFAZ ----------------

# Función para añadir un mensaje al área de chat
def agregar_mensaje(origen, texto):
    # Permite editar temporalmente el widget de texto
    chat.config(state="normal")

    # Si el mensaje viene del cliente, se arma con el prefijo "Tú"
    if origen == "cliente":
        linea = "Tú: " + texto
        # Inserta una separación visual
        chat.insert(tk.END, "\n", "sep")
        # Inserta el texto con el estilo de cliente
        chat.insert(tk.END, linea + "\n", "cliente")
    # Si el mensaje viene del bot, se arma con el prefijo de asistente
    else:
        linea = "Asistente Bancolombia (IA): " + texto
        # Inserta una separación visual
        chat.insert(tk.END, "\n", "sep")
        # Inserta el texto con el estilo de bot
        chat.insert(tk.END, linea + "\n", "bot")

    # Guarda la línea completa en el historial de mensajes
    historial.append(linea)
    # Desplaza la vista del chat hacia el final para ver el último mensaje
    chat.see(tk.END)
    # Vuelve a deshabilitar la edición del widget de texto
    chat.config(state="disabled")


# Función que se ejecuta al enviar un mensaje, ya sea manual o con botón rápido
def enviar_mensaje(desde_boton=False, texto_predefinido=""):
    # Si se llamó desde un botón rápido, usa el texto que se le pasó
    if desde_boton:
        texto_usuario = texto_predefinido
    # Si se escribe en la caja de texto, toma el contenido del Entry
    else:
        texto_usuario = entrada.get().strip()

    # Si el texto está vacío, no hace nada
    if texto_usuario == "":
        return

    # Agrega el mensaje del cliente al chat
    agregar_mensaje("cliente", texto_usuario)

    # Si el mensaje fue escrito en el Entry, se limpia la caja de texto
    if not desde_boton:
        entrada.delete(0, tk.END)

    # Llama a la función de lógica para obtener la respuesta del bot
    respuesta = obtener_respuesta_bot(texto_usuario)
    # Agrega el mensaje de respuesta al chat
    agregar_mensaje("bot", respuesta)


# Función que se llama cuando el usuario presiona Enter en el teclado
def enviar_enter(evento):
    # Llama a la función enviar_mensaje sin texto predefinido
    enviar_mensaje()


# ---------------- INTERFAZ TIPO WHATSAPP ----------------

# Crea la ventana principal de la aplicación
root = tk.Tk()
# Asigna un título a la ventana
root.title("Bancolombia - Asistente IA")
# Define el tamaño inicial de la ventana
root.geometry("420x650")
# Coloca un color de fondo verde similar a WhatsApp en la ventana principal
root.configure(bg="#075E54")

# Crea un marco para la barra superior (cabecera del chat)
header = tk.Frame(root, bg="#075E54", height=60)
# Empaca el marco en la parte superior de la ventana, ocupando todo el ancho
header.pack(fill=tk.X)

# Agrega un texto que simula un botón de regresar
tk.Label(header, text="◄", bg="#075E54", fg="white", font=("Segoe UI", 14)).pack(side=tk.LEFT, padx=5)
# Agrega un "avatar" con la letra B sobre un fondo verde claro
tk.Label(header, text="B", bg="#25D366", fg="white",
         font=("Segoe UI", 12, "bold"), width=2, height=1).pack(side=tk.LEFT, padx=5, pady=8)

# Crea un marco interno para los textos de nombre y estado
top_text = tk.Frame(header, bg="#075E54")
# Empaca ese marco a la izquierda
top_text.pack(side=tk.LEFT)
# Texto con el nombre del contacto, en este caso Bancolombia
tk.Label(top_text, text="Bancolombia", bg="#075E54", fg="white",
         font=("Segoe UI", 12, "bold")).pack(anchor="w")
# Texto que muestra el estado en línea del asistente
tk.Label(top_text, text="en línea", bg="#075E54", fg="#C6F6D5",
         font=("Segoe UI", 9)).pack(anchor="w")

# Crea un marco que contendrá el área del chat
chat_frame = tk.Frame(root, bg="#ECE5DD")
# Empaca el marco ocupando todo el espacio disponible
chat_frame.pack(fill=tk.BOTH, expand=True)

# Crea el widget de texto donde se verán los mensajes de la conversación
chat = tk.Text(chat_frame, bg="#ECE5DD", fg="black",
               font=("Segoe UI", 10), wrap="word", bd=0)
# Empaca el widget de texto dentro del marco del chat
chat.pack(fill=tk.BOTH, expand=True, side=tk.LEFT, padx=5, pady=5)

# Crea una barra de desplazamiento vertical para el chat
scroll = tk.Scrollbar(chat_frame, command=chat.yview)
# Empaca la barra a la derecha del área del chat
scroll.pack(side=tk.RIGHT, fill=tk.Y)
# Conecta la barra de desplazamiento con el widget de texto
chat.config(yscrollcommand=scroll.set)

# Configura el estilo de los mensajes del cliente
chat.tag_config("cliente", background="#DCF8C6", justify="right",
                lmargin1=80, lmargin2=80, rmargin=10, spacing3=5, font=("Segoe UI", 10))
# Configura el estilo de los mensajes del bot
chat.tag_config("bot", background="#FFFFFF", justify="left",
                lmargin1=10, lmargin2=10, rmargin=80, spacing3=5, font=("Segoe UI", 10))
# Configura un estilo para la separación entre mensajes
chat.tag_config("sep", spacing3=3)

# Deshabilita la edición directa del widget de texto
chat.config(state="disabled")

# Crea un marco para la barra inferior donde estará el campo de entrada y el botón de enviar
bottom = tk.Frame(root, bg="#ECE5DD")
# Empaca este marco en la parte inferior de la ventana
bottom.pack(fill=tk.X)

# Crea el campo de entrada de texto para que el usuario escriba sus mensajes
entrada = tk.Entry(bottom, font=("Segoe UI", 11), bd=0)
# Empaca el campo de entrada ocupando todo el ancho disponible
entrada.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(8, 2), pady=6)

# Crea el botón de enviar mensajes con el texto "Enviar"
btn_enviar = tk.Button(bottom, text="Enviar", command=enviar_mensaje,
                       bg="#128C7E", fg="white", bd=0, font=("Segoe UI", 10, "bold"))
# Empaca el botón de enviar a la derecha del campo de texto
btn_enviar.pack(side=tk.RIGHT, padx=(2, 8), pady=6)

# Asocia la tecla Enter en el campo de entrada para enviar el mensaje
entrada.bind("<Return>", enviar_enter)

# Crea un marco para los botones de opciones rápidas
quick = tk.Frame(root, bg="#ECE5DD")
# Empaca este marco en la parte inferior de la ventana
quick.pack(fill=tk.X)

# Crea un marco interno para centrar los botones dentro del área rápida
inner = tk.Frame(quick, bg="#ECE5DD")
# Empaca el marco interno con un pequeño espacio vertical
inner.pack(pady=4)

# Crea el botón rápido para preguntar por horarios
tk.Button(inner, text="Horarios", font=("Segoe UI", 9), bd=0, bg="#FFFFFF",
          command=lambda: enviar_mensaje(True, "Quiero saber los horarios de atención")).pack(side=tk.LEFT, padx=5)

# Crea el botón rápido para bloquear la tarjeta
tk.Button(inner, text="Bloquear tarjeta", font=("Segoe UI", 9), bd=0, bg="#FFFFFF",
          command=lambda: enviar_mensaje(True, "Perdí mi tarjeta y necesito bloquearla")).pack(side=tk.LEFT, padx=5)

# Crea el botón rápido para consultar saldo
tk.Button(inner, text="Consultar saldo", font=("Segoe UI", 9), bd=0, bg="#FFFFFF",
          command=lambda: enviar_mensaje(True, "Quiero consultar mi saldo")).pack(side=tk.LEFT, padx=5)

# Crea el botón rápido para preguntar por privacidad de datos
tk.Button(inner, text="Privacidad", font=("Segoe UI", 9), bd=0, bg="#FFFFFF",
          command=lambda: enviar_mensaje(True, "Quiero saber cómo cuidan mis datos personales")).pack(side=tk.LEFT, padx=5)

# Añade un primer mensaje del bot cuando se abre la aplicación
agregar_mensaje(
    "bot",
    "Hola, soy el asistente virtual de Bancolombia.\n"
    "Estoy aquí para orientarte con información clara, segura y útil.\n"
    "No compartas claves ni datos sensibles por este chat."
)

# Inicia el bucle principal de la interfaz gráfica para que la ventana se mantenga abierta
root.mainloop()
