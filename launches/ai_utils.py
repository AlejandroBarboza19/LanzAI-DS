import requests

def obtener_lanzamientos(exitosos=None):
    """
    Obtiene lanzamientos desde el endpoint de Django.
    - Si exitosos=True → solo devuelve los exitosos
    - Si exitosos=False → solo los fallidos
    - Si exitosos=None → devuelve todos
    """
    url = "http://127.0.0.1:8000/api/launches/"
    response = requests.get(url)
    
    if response.status_code != 200:
        return []
    
    lanzamientos = response.json()
    
    if exitosos is None:
        return lanzamientos
    
    return [l for l in lanzamientos if l["success"] == exitosos]


def obtener_lanzamiento_por_nombre(nombre):
    """
    Busca un lanzamiento específico por nombre.
    Devuelve el diccionario del lanzamiento si existe, sino None.
    """
    lanzamientos = obtener_lanzamientos()
    
    for launch in lanzamientos:
        if launch["name"].lower() == nombre.lower():
            return launch
    return None


def responder_pregunta(pregunta):
    """
    Responde preguntas relacionadas con lanzamientos.
    Casos soportados:
    - "exitoso" → lista de lanzamientos exitosos
    - "dime los detalles de <nombre>" → detalles de un lanzamiento específico
    - cualquier otra cosa → devuelve todos los lanzamientos
    """
    pregunta = pregunta.lower()

    if "exitoso" in pregunta:
        lanzamientos = obtener_lanzamientos(exitosos=True)
        return [f"{l['name']} ({l['date_utc']})" for l in lanzamientos]

    elif "dime los detalles de" in pregunta:
        nombre = pregunta.replace("dime los detalles de ", "").strip()
        launch = obtener_lanzamiento_por_nombre(nombre)
        if launch:
            return f"{launch['name']} ({launch['date_utc']}), Éxito: {launch['success']}, Detalles: {launch['details']}"
        else:
            return "No se encontró el lanzamiento."

    else:
        lanzamientos = obtener_lanzamientos()
        return [l["name"] for l in lanzamientos]
