#Cadena de 600 caracteres para probar el límite máximo de la pregunta
LARGA = "a" * 600

CASOS = [
    #--- Casos válidos ---
    {"id": "V-01", "descripcion": "consulta con respuesta en el manual",
     "metodo": "POST", "ruta": "/consultas_v2",
     "json": {"pregunta": "Cual es el plazo para devolver un producto?"},
     "estado": 200, "contiene": "30 días"},
    {"id": "V-02", "descripcion": "consulta que el manual no cubre (sin fuentes)",
     "metodo": "POST", "ruta": "/consultas_v2",
     "json": {"pregunta": "Venden gift cards?"},
     "estado": 200, "contiene": '"fuentes":[]'},
    {"id": "V-03", "descripcion": "estado de un pedido existente",
     "metodo": "GET", "ruta": "/envios/PED-1001",
     "estado": 200, "contiene": "En tránsito"},
    {"id": "V-04", "descripcion": "comprobacion de salud",
     "metodo": "GET", "ruta": "/bienvenido",
     "estado": 200, "contiene": "Bienvenido"},

    #--- Casos inválidos ---
    {"id": "I-01", "descripcion": "falta el campo pregunta",
     "metodo": "POST", "ruta": "/consultas_v2", "json": {},
     "estado": 422, "contiene": "entrada_invalida"},
    {"id": "I-02", "descripcion": "pregunta vacia",
     "metodo": "POST", "ruta": "/consultas_v2", "json": {"pregunta": ""},
     "estado": 422, "contiene": "at least 3 characters"},
    {"id": "I-03", "descripcion": "pregunta solo con espacios",
     "metodo": "POST", "ruta": "/consultas_v2", "json": {"pregunta": "   "},
     "estado": 422, "contiene": "at least 3 characters"},
    {"id": "I-04", "descripcion": "pregunta de 600 caracteres",
     "metodo": "POST", "ruta": "/consultas_v2", "json": {"pregunta": LARGA},
     "estado": 422, "contiene": "at most 500 characters"},
    {"id": "I-05", "descripcion": "pregunta con tipo incorrecto",
     "metodo": "POST", "ruta": "/consultas_v2", "json": {"pregunta": 123},
     "estado": 422, "contiene": "valid string"},
    {"id": "I-06", "descripcion": "cuerpo que no es JSON valido",
     "metodo": "POST", "ruta": "/consultas_v2", "contenido": '{"pregunta": ',
     "estado": 422, "contiene": "JSON decode error"},
    {"id": "I-07", "descripcion": "identificador de pedido mal formado",
     "metodo": "GET", "ruta": "/envios/ABC",
     "estado": 422, "contiene": "pedido_id"},
    {"id": "I-08", "descripcion": "pedido que no existe",
     "metodo": "GET", "ruta": "/envios/PED-9999",
     "estado": 404, "contiene": "no_encontrado"},
    {"id": "I-09", "descripcion": "metodo no permitido",
     "metodo": "GET", "ruta": "/consultas_v2",
     "estado": 405, "contiene": "metodo_no_permitido"},
    {"id": "I-10", "descripcion": "ruta que no existe",
     "metodo": "GET", "ruta": "/ruta-inexistente",
     "estado": 404, "contiene": "no_encontrado"},
]


def ejecutar_caso(cliente, caso):
    """Envía el caso con cualquier cliente que tenga .request() y devuelve (ok, estado, cuerpo)."""
    if "contenido" in caso:
        r = cliente.request(
            caso["metodo"],
            caso["ruta"],
            content=caso["contenido"],
            headers={"Content-Type": "application/json"},
        )
    else:
        r = cliente.request(
            caso["metodo"],
            caso["ruta"],
            json=caso.get("json"),
        )
    ok = r.status_code == caso["estado"] and caso["contiene"] in r.text
    return ok, r.status_code, r.text
