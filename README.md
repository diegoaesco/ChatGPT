# Tutorial: primera automatización con Codex + Google Calendar (sin ser programador)

## 1) Explicación breve

### ¿Qué es Codex y para qué te sirve en trabajo real?
Codex es un asistente técnico que puede:
- explicar conceptos sin tecnicismos,
- crear y editar archivos,
- ejecutar comandos,
- ayudarte a probar y corregir errores,
- automatizar tareas repetitivas.

En el trabajo real esto te sirve para, por ejemplo:
- generar scripts para ahorrar tiempo,
- integrar herramientas (como calendario, hojas de cálculo o APIs),
- documentar procesos,
- mantener proyectos con cambios pequeños y seguros.

### ¿Cómo empezar desde cero (flujo básico)?
1. **Elige una carpeta de proyecto** (por ejemplo `calendar-bot/`).
2. **Abre Codex en esa carpeta** para que vea y gestione esos archivos.
3. **Pide una tarea pequeña y concreta**.
   - Ejemplo: “Crea un script en Python que reciba texto y lo convierta en título + fecha + duración”.
4. **Ejecuta y revisa**.
5. **Itera** con mejoras cortas.

### Formas de trabajo recomendadas
- **Tareas simples:** pedir una sola cosa por vez.
- **Iteración:** “haz esto”, “ahora cambia esto otro”.
- **Depuración:** pegar error exacto y pedir causa + arreglo.
- **Automatización:** convertir pasos manuales en comando único.
- **Mantenimiento:** tests básicos y documentación para no romper lo que ya funciona.

### ¿Qué necesitas para conectar Google Calendar?
- Cuenta de Google.
- Proyecto en Google Cloud.
- API de Google Calendar habilitada.
- Credenciales OAuth (tipo aplicación de escritorio) y archivo `credentials.json`.
- Primera autorización en navegador para generar `token.json`.

---

## 2) Plan (paso a paso)

1. Crear entorno local de Python.
2. Instalar dependencias.
3. Configurar variables de entorno (`.env`).
4. Crear credenciales de Google Calendar (`credentials.json`).
5. Ejecutar comando con texto natural para crear evento.
6. Probar parser con tests.
7. Revisar errores comunes.

---

## 3) Código (proyecto mínimo funcional)

### Estructura de archivos

```text
calendar-bot/
├─ app/
│  ├─ main.py
│  ├─ parser.py
│  └─ calendar_client.py
├─ tests/
│  └─ test_parser.py
├─ requirements.txt
├─ .env.example
└─ README.md
```

### Dependencias

- `google-api-python-client`
- `google-auth-httplib2`
- `google-auth-oauthlib`
- `python-dotenv`
- `pytest`

### Variables de entorno
Copia `.env.example` a `.env` y ajusta valores:

```env
CALENDAR_TIMEZONE=Europe/Madrid
GOOGLE_CALENDAR_ID=primary
GOOGLE_CLIENT_SECRET_FILE=credentials.json
GOOGLE_TOKEN_FILE=token.json
```

### Ejemplo de uso

```bash
python -m app.main "mañana a las 15 reunión con Ana 45 minutos"
```

Formato soportado en esta primera versión:
- Día: `hoy`, `mañana`, `pasado mañana`
- Hora: `a las 15` o `a las 15:30`
- Duración: `45 minutos`, `1 hora`, `2 horas`

---

## 4) Guía de puesta en marcha (exacta)

### Paso A — Preparar entorno local

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

### Paso B — Configurar Google Cloud (credenciales)
1. Ve a Google Cloud Console.
2. Crea un proyecto nuevo (o usa uno existente).
3. Habilita **Google Calendar API**.
4. Configura pantalla de consentimiento OAuth (tipo externo está bien para pruebas).
5. Crea credenciales **OAuth client ID** tipo **Desktop app**.
6. Descarga el JSON y guárdalo como `credentials.json` en la raíz del proyecto.

### Paso C — Primera ejecución

```bash
python -m app.main "mañana a las 15 reunión con Ana 45 minutos"
```

Qué pasará:
- Se abrirá navegador para autorizar.
- Se guardará `token.json` localmente.
- Se creará el evento y verás enlace de confirmación.

### Paso D — Pruebas básicas

```bash
pytest -q
```

Incluidas:
- Parseo de duración en minutos.
- Duración por defecto (60 min).
- Duración en horas.

---

## Errores comunes y solución rápida

1. **`FileNotFoundError: credentials.json`**
   - Falta el archivo o nombre incorrecto.
2. **`invalid_grant` o problema de token**
   - Borra `token.json` y ejecuta de nuevo para reautorizar.
3. **No interpreta la frase**
   - Usa formato compatible: “mañana a las 15 ... 45 minutos”.
4. **Zona horaria incorrecta**
   - Ajusta `CALENDAR_TIMEZONE` en `.env`.

---

## Próximas mejoras recomendadas
- Soportar fechas exactas (“el 25/04 a las 10”).
- Añadir descripción y ubicación del evento.
- Añadir modo “simulación” (no crear evento real).
- Integrar con chat o formulario para uso diario.
