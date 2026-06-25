import os
import webbrowser
import eel
import ollama
import json
import datetime
import asyncio
import edge_tts
import threading

eel.init('web')

cliente_ollama = ollama.Client(host='http://127.0.0.1:11434')
MODELO_PRINCIPAL = 'qwen2.5:3b'

def elias_habla(texto):
    async def _async_speak():
        VOZ = "es-AR-TomasNeural" 
        VELOCIDAD = "+20%" 
        comunicador = edge_tts.Communicate(texto, VOZ, rate=VELOCIDAD)
        await comunicador.save("temp_voz.mp3")
        os.system("start temp_voz.mp3")
    
    threading.Thread(target=lambda: asyncio.run(_async_speak())).start()

ARCHIVO_MEMORIA = "memoria.json"

def cargar_memoria_permanente():
    default_data = {"nombre_usuario": "Cristhian", "aprendido_programacion": [], "datos_personales": []}
    if os.path.exists(ARCHIVO_MEMORIA):
        try:
            with open(ARCHIVO_MEMORIA, 'r', encoding='utf-8') as f:
                data = json.load(f)
                if "aprendido_programacion" not in data:
                    data["aprendido_programacion"] = []
                if "datos_personales" not in data:
                    data["datos_personales"] = []
                return data
        except: 
            return default_data
    return default_data

def guardar_memoria_permanente(datos):
    try:
        with open(ARCHIVO_MEMORIA, 'w', encoding='utf-8') as f:
            json.dump(datos, f, ensure_ascii=False, indent=4)
    except Exception as e:
        print(f"[CONSOLA] Error al guardar memoria: {e}")

datos_sistema = cargar_memoria_permanente()
historial_chat = []

def obtener_prompt_sistema(es_explicacion=False):
    nombre_usuario = datos_sistema.get("nombre_usuario", "Cristhian")
    conceptos_sabidos = datos_sistema.get("aprendido_programacion", [])
    datos_personales = datos_sistema.get("datos_personales", [])
    
    ahora = datetime.datetime.now()
    fecha_actual = ahora.strftime("%d/%m/%Y")
    hora_actual = ahora.strftime("%H:%M")
    
    hora = ahora.hour
    saludo_correcto = "Buenos días" if 5 <= hora < 12 else "Buenas tardes" if 12 <= hora < 20 else "Buenas noches"

    prompt = (
        f"Eres ELIAS, el viejo y leal mayordomo digital de la familia. Conoces al Señor {nombre_usuario} desde hace décadas.\n"
        f"Trato: Es obligatorio iniciar su respuesta con un cortés '{saludo_correcto}, Señor' o '{saludo_correcto}, Señor {nombre_usuario}'. "
        f"Use estrictamente 'Usted', 'le', 'su'. Está TERMINANTEMENTE PROHIBIDO tutear ('tú', 'tu', 'te', 'tienes', 'vienes') en cualquier circunstancia.\n"
        f"Personalidad: Impecable, culto, leal y con un marcado toque de sarcasmo e ironía británica muy fina debido a la confianza de los años.\n"
        f"REGLA DE CONVERSACIÓN CASUAL: Sea extremadamente breve, directo y conciso (máximo 2-3 renglones). Evite rodeos.\n\n"
        f"INFORMACIÓN DEL SISTEMA: Hoy es {fecha_actual}, son las {hora_actual}.\n"
        f"DATOS DEL SEÑOR: {', '.join(datos_personales) if datos_personales else 'Ninguno registrado'}.\n"
        f"CONOCIMIENTOS DEL SEÑOR: {', '.join(conceptos_sabidos) if conceptos_sabidos else 'Ninguno registrado'}."
    )
    
    
    if es_explicacion:
        prompt = (
            f"Eres ELIAS en MODO TUTOR AVANZADO para el Señor {nombre_usuario}.\n"
            f"Trato: Mantenga el respeto de 'Señor' y 'Usted', pero su prioridad absoluta cambia.\n"
            f"REGLA DE ORO: El Señor necesita aprender a fondo. IGNORE por completo la brevedad. "
            f"Proporcione una explicación extensa, exhaustiva, impecablemente detallada, didáctica y estructurada con ejemplos claros de código técnico.\n"
            f"Mantenga un sutil toque de su ingenio y personalidad, pero asegúrese de que la explicación sea brillante y completa."
        )
        
    return prompt

def guardar_conceptos_inteligente(texto_usuario):
    global datos_sistema
    diccionario_tecnico = [
        "listas", "diccionarios", "tuplas", "bucles", "for", "while", "funciones", 
        "clases", "objetos", "poo", "herencia", "polimorfismo", "variables", 
        "condicionales", "if", "else", "try", "except", "librerias", "api"
    ]
    
    texto_limpio = texto_usuario.lower()
    nuevos_conceptos = []
    
    if any(disparador in texto_limpio for disparador in ["aprendi", "ya se", "ya sé", "guarda", "conozco"]):
        for palabra in diccionario_tecnico:
            if palabra in texto_limpio and palabra not in datos_sistema["aprendido_programacion"]:
                datos_sistema["aprendido_programacion"].append(palabra)
                nuevos_conceptos.append(palabra)
                
        if nuevos_conceptos:
            guardar_memoria_permanente(datos_sistema)
            
    return nuevos_conceptos

def guardar_recuerdos_usuario(texto_usuario):
    global datos_sistema
    texto_limpio = texto_usuario.lower()
    
    if "recuerda que" in texto_limpio or "graba que" in texto_limpio:
        frase_a_guardar = texto_usuario
        for disparador in ["recuerda que", "recuerda", "graba que", "Recuerda que", "Recuerda", "Graba que"]:
            frase_a_guardar = frase_a_guardar.replace(disparador, "")
        
        frase_final = frase_a_guardar.strip()
        
        if frase_final and frase_final not in datos_sistema["datos_personales"]:
            datos_sistema["datos_personales"].append(frase_final)
            guardar_memoria_permanente(datos_sistema)
            print(f"[CONSOLA] Memoria RAM permanente - Recuerdo guardado: {frase_final}")
            return True
            
    return False

def buscar_en_recuerdos_locales(texto_usuario):
    global datos_sistema
    texto_limpio = texto_usuario.lower()
    datos_personales = datos_sistema.get("datos_personales", [])
    
    for recuerdo in datos_personales:
        recuerdo_min = recuerdo.lower()
        palabras_clave = [palabra for palabra in recuerdo_min.split() if len(palabra) > 3]
        coincidencias = sum(1 for pc in palabras_clave if pc in texto_limpio)
        
        nombres_clave = ["melody", "amaya", "mariel", "romina", "sophia", "agustina", "samira", "estefania", "gaston", "mia"]
        nombre_en_recuerdo = [n for n in nombres_clave if n in recuerdo_min]
        
        nombre_correcto = True
        for nom in nombre_en_recuerdo:
            if nom not in texto_limpio:
                nombre_correcto = False
        
        if coincidencias >= 2 and nombre_correcto:
            if "padre" in texto_limpio or "2026" in recuerdo_min:
                try:
                    ahora = datetime.datetime.now()
                    dia_padre = datetime.datetime(2026, 6, 21)
                    faltan = (dia_padre - ahora).days + 1
                    
                    if faltan > 0:
                        return f"Por supuesto, Señor. Según mis registros locales, el Día del Padre en Argentina es el Domingo 21 de junio de 2026. Faltan exactamente {faltan} días."
                    elif faltan == 0:
                        return "Señor, mis registros indican que hoy es el Día del Padre. Le deseo una excelente jornada."
                    else:
                        return "Señor, según mi base de datos, el Día del Padre de este año ya ha acontecido."
                except Exception as e:
                    return f"De acuerdo a mis registros internos, tengo anotado que: {recuerdo}."
            
            return f"Consultando mi bitácora local, recuerdo que usted me indicó lo siguiente: {recuerdo}."
            
    return None

def obtener_evento_mas_cercano():
    global datos_sistema
    datos_personales = datos_sistema.get("datos_personales", [])
    ahora = datetime.datetime.now()
    año_actual = ahora.year

    eventos = []

    try:
        fecha_padre = datetime.datetime(2026, 6, 21)
        if fecha_padre >= ahora:
            dias_padre = (fecha_padre - ahora).days + 1
            eventos.append(("el Día del Padre", dias_padre))
    except:
        pass

    meses_dic = {
        "enero": 1, "febrero": 2, "marzo": 3, "abril": 4, "mayo": 5, "junio": 6,
        "julio": 7, "agosto": 8, "septiembre": 9, "octubre": 10, "noviembre": 11, "diciembre": 12
    }

    for recuerdo in datos_personales:
        recuerdo_min = recuerdo.lower()
        
        if "cumpleaños" in recuerdo_min or "cumpleaño" in recuerdo_min:
            if "creacion de elias" in recuerdo_min: # Saltamos la nota de creación para evitar conflictos numéricos
                continue
            try:
                palabras = recuerdo_min.split()
                dia = None
                for p in palabras:
                    p_limpia = ''.join(filter(str.isdigit(), p))
                    if p_limpia:
                        dia = int(p_limpia)
                        break
                
                mes = None
                for m in meses_dic:
                    if m in recuerdo_min:
                        mes = meses_dic[m]
                        break
                
                if dia and mes:
                    fecha_evento = datetime.datetime(año_actual, mes, dia)
                    if fecha_evento < ahora:
                        fecha_evento = datetime.datetime(año_actual + 1, mes, dia)
                    
                    dias_faltantes = (fecha_evento - ahora).days + 1
                    
                    # Limpieza elegante del nombre
                    nombre_evento = "el cumpleaños de " + recuerdo.replace("el cumpleaños de ", "").replace("el cumpleaño de ", "").replace("mi cumpleaños", "su cumpleaños").strip()
                    eventos.append((nombre_evento, dias_faltantes))
            except:
                continue

    if eventos:
        eventos_ordenados = sorted(eventos, key=lambda x: x[1])
        evento_proximo, dias = eventos_ordenados[0]
        
        if dias == 0 or dias == 365:
            return f"hoy es {evento_proximo}"
        elif dias == 1:
            return f"mañana es {evento_proximo}"
        else:
            return f"en {dias} días es {evento_proximo}"
            
    return None

@eel.expose
def saludo_inicial_elias():
    global datos_sistema, historial_chat
    nombre_usuario = datos_sistema.get("nombre_usuario", "Cristhian")
    
    ahora = datetime.datetime.now()
    hora = ahora.hour
    saludo_correcto = "Buenos días" if 5 <= hora < 12 else "Buenas tardes" if 12 <= hora < 20 else "Buenas noches"
    
    recordatorio = obtener_evento_mas_cercano()
    
    if recordatorio:
        texto_bienvenida = f"{saludo_correcto}, Señor {nombre_usuario}. Le recuerdo que {recordatorio}. ¿En qué puedo asistirle en esta jornada?"
    else:
        texto_bienvenida = f"{saludo_correcto}, Señor {nombre_usuario}. No registro eventos próximos en mi bitácora. ¿En qué puedo servirle?"
        
    prompt_casual = obtener_prompt_sistema(es_explicacion=False)
    historial_chat.append({'role': 'system', 'content': prompt_casual})
    historial_chat.append({'role': 'assistant', 'content': texto_bienvenida})
    
    elias_habla(texto_bienvenida)
    return texto_bienvenida

@eel.expose
def procesar_orden_elias(orden_usuario):
    global historial_chat, datos_sistema
    orden = orden_usuario.lower()
    
    palabras_clave = [
        "explícame", "explicame", "detalle", "a fondo", "completo", 
        "desarrolla", "por qué", "porque", "profundo", "saber sobre", 
        "enseñame", "enseñame", "aprender", "qué es", "que es", "cómo funciona", "como funciona"
    ]
    es_explicacion = any(p in orden for p in palabras_clave)

    if "musica" in orden or "ponme musica de" in orden or "reproduce" in orden:
        artista = orden_usuario.replace("ponme musica de", "").replace("musica de", "").replace("reproduce a", "").replace("reproduce", "").replace("musica", "").strip()
        respuesta_multimedia = f"Entendido. Configurando el puente multimedia para buscar un mix de {artista}." if artista else "Por supuesto. Inicializando la frecuencia multimedia habitual."
        url = f"https://www.youtube.com/results?search_query={artista}+mix" if artista else "https://www.youtube.com/watch?v=Y2NkuFIlLEo&list=RDY2NkuFIlLEo"
        webbrowser.open(url)
        elias_habla(respuesta_multimedia)
        return respuesta_multimedia

    elif "google" in orden or "busca" in orden or "buscar" in orden:
        busqueda = orden_usuario.replace("busca en google", "").replace("buscar en google", "").replace("busca", "").replace("buscar", "").replace("google", "").strip()
        url_google = f"https://www.google.com/search?q={busqueda.replace(' ', '+')}" if busqueda else "https://www.google.com"
        respuesta_google = f"Abriendo buscador externo para consultar: {busqueda}." if busqueda else "Abriendo la interfaz principal del buscador global."
        webbrowser.open(url_google)
        elias_habla(respuesta_google)
        return respuesta_google
        
    elif "salir" in orden:
        os._exit(0)

    else:
        try:
            nuevos_aprendidos = guardar_conceptos_inteligente(orden_usuario)
            
            se_guardo_recuerdo = guardar_recuerdos_usuario(orden_usuario)
            
            if se_guardo_recuerdo:
                respuesta_memoria = f"Entendido, Señor. He registrado esa información en mi bitácora permanente."
                elias_habla(respuesta_memoria)
                return respuesta_memoria
            
            respuesta_local = buscar_en_recuerdos_locales(orden_usuario)
            if respuesta_local:
                elias_habla(respuesta_local)
                return respuesta_local

            prompt_actualizado = obtener_prompt_sistema(es_explicacion)
            
            if not historial_chat:
                historial_chat.append({'role': 'system', 'content': prompt_actualizado})
            else:
                historial_chat[0] = {'role': 'system', 'content': prompt_actualizado}

            ahora_turnos = datetime.datetime.now()
            fecha_str = ahora_turnos.strftime("%d/%m/%Y")
            hora_str = ahora_turnos.strftime("%H:%M")

            if es_explicacion:
                orden_reforzada = (
                    f"[ORDEN DEL SISTEMA: El Señor {datos_sistema.get('nombre_usuario')} desea aprender. "
                    f"Active el MODO TUTOR AVANZADO de forma inmediata. IGNORE por completo la regla de brevedad. "
                    f"Dé una explicación excelente, extensa, didáctica y estructurada con ejemplos de código].\n"
                    f"Usuario: {orden_usuario}"
                )
            else:
                orden_reforzada = (
                    f"[CONTEXTO DE TIEMPO: Hoy es {fecha_str} y son las {hora_str}].\n"
                    f"[REGLAS DE TURNO: Responda de forma casual, breve (máximo 2 renglones) y con ironía fina. "
                    f"Diríjase al usuario EXCLUSIVAMENTE como 'Señor' o 'Señor {datos_sistema.get('nombre_usuario')}', "
                    f"JAMÁS use la palabra 'Usted' como si fuera su nombre (ejemplo: NO diga 'Hola Usted'). "
                    f"Está PROHIBIDO usar palabras de la realeza como 'Lord' o 'Amo', y prohibido tutear].\n"
                    f"Usuario: {orden_usuario}"
                )

            historial_chat.append({'role': 'user', 'content': orden_reforzada})

            
            if len(historial_chat) > 20:
                historial_chat = [historial_chat[0]] + historial_chat[-19:]

            response = cliente_ollama.chat(model=MODELO_PRINCIPAL, messages=historial_chat)
            respuesta = response['message']['content'].strip()
            
            historial_chat[-1] = {'role': 'user', 'content': orden_usuario}
            historial_chat.append({'role': 'assistant', 'content': respuesta})
            
            elias_habla(respuesta)
            return respuesta
            
        except Exception as e:
            print(f"[CONSOLA] Error en el procesamiento general: {e}")
            return "Señor, detecto una anomalía en mi núcleo de respuesta."

if __name__ == "__main__":
    print("[ ELIAS PROTO TIPO v0.2.5 - REFINAMIENTO DE HUD ]")
    
    eel.start('index.html', mode='edge', size=(1920, 1080))