# Agente de voz con IA

Agente de voz conversacional que corre en tu computador. Hablas por el micrófono, el agente escucha, procesa lo que dijiste, y te responde con voz generada por IA. Construido para entender cómo funcionan los pipelines de voz que usan empresas de agentes conversacionales.

## Cómo funciona

```
Micrófono → STT → LLM → TTS → Parlante
```

- **STT** — Whisper via Groq convierte tu voz a texto
- **LLM** — Llama 3.3 (Meta) via Groq procesa el texto y genera una respuesta
- **TTS** — ElevenLabs convierte la respuesta a voz

## Requisitos

- Python 3.10 o superior
- FFmpeg instalado en el sistema
- Cuenta gratuita en Groq (console.groq.com)
- Cuenta gratuita en ElevenLabs (elevenlabs.io)

## Instalación

### 1. Instalar FFmpeg

```bash
winget install ffmpeg
```

### 2. Instalar las librerías

```bash
pip install -r requirements.txt
```

### 3. Configurar las API keys

Crea un archivo `.env` en la carpeta del proyecto con esto:

```
GROQ_API_KEY=tu-key-de-groq
ELEVENLABS_API_KEY=tu-key-de-elevenlabs
```

### 4. Correr el agente

```bash
python agente.py
```

## Cómo usarlo

Cuando veas `Escuchando...` habla por el micrófono. El agente graba 5 segundos, transcribe lo que dijiste, genera una respuesta, y la reproduce en voz. Para terminar presiona `Ctrl+C`.

## Configuración

En la parte de arriba de `agente.py` puedes cambiar:

- `DURACION` — segundos de grabación por turno, por defecto 5
- `language` — idioma del STT, por defecto `"es"` para español
- `voice_id` — la voz de ElevenLabs que usa el agente
- El system prompt — define la personalidad y comportamiento del agente

## Tecnologías

- Python 3
- Groq API — STT con Whisper y LLM con Llama 3.3
- ElevenLabs API — texto a voz
- sounddevice — grabación de audio desde el micrófono
