# Asistente de soporte

Servicio que responde preguntas sobre devoluciones y envíos. Tiene dos piezas: una API (`api`) y una interfaz web mínima (`interfaz`). Ambas corren en contenedores con Docker Compose.

## Requisitos

- Docker abierto: Docker Desktop en Windows y macOS, o Docker Engine en Linux. Comprueba que responde con `docker compose version`.
- Los puertos 8000 y 8080 libres en tu equipo.
- Para ejecutar los verificadores fuera de Docker: Python 3.11 o superior y las librerías de `requirements.txt`.

## Configuración

1. Copia `.env.example` como .env en la raíz del repositorio. El archivo .env no se sube a git.
2. Completa las variables:
   - `GEMINI_API_KEY`: clave de la API de Gemini. Puede quedar vacía; el servicio arranca igual.

Docker Compose lee .env automáticamente al arrancar. Las variables entran al contenedor al arrancar, no se graban en la imagen.

## Cómo arrancar

Desde la raíz del repositorio:

```
docker compose up -d --build
```

Construye las imágenes, crea la red privada y arranca `api`. `interfaz` espera a que `api` esté sana.

## Cómo comprobar que funciona

1. Ejecuta `docker compose ps`. `api` e `interfaz` deben aparecer como `running (healthy)`.
2. Abre http://127.0.0.1:8080 en el navegador, escribe una pregunta sobre devoluciones y pulsa Preguntar.
3. Opcional: `python verificar_stack.py` levanta la composición, la comprueba y la apaga. Al terminar deja todo detenido, así que no lo ejecutes si quieres dejarla encendida.

## Cómo detener

```
docker compose down
```

Detiene y elimina los contenedores y la red del proyecto.

## Problemas frecuentes

- `port is already allocated` en 8000 u 8080: otro programa usa el puerto. Libéralo o cambia el número de la izquierda en `compose.yml`, por ejemplo `"8001:8000"`.
- La interfaz responde 502: la API no está disponible. Revisa `docker compose logs api`.
- `docker` no responde: abre Docker y espera a que el motor esté activo.
