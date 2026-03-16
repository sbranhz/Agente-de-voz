import os
import tempfile
import sounddevice as sd
import numpy as np
from scipy.io.wavfile import write
from groq import Groq
from elevenlabs.client import ElevenLabs
from elevenlabs import play
from dotenv import load_dotenv

# keys del archivo .env
load_dotenv()

# configuracion
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
ELEVENLABS_API_KEY = os.environ.get("ELEVENLABS_API_KEY")

# duracion de grabacion secs
DURACION = 5
SAMPLE_RATE = 44100

# clientes
groq_client = Groq(api_key=GROQ_API_KEY)
elevenlabs_client = ElevenLabs(api_key=ELEVENLABS_API_KEY)

# historial de conversacion
historial = [
    {"role": "system", "content": """Eres un agente de ventas amable, cordial y directo. 
     Responde siempre en frases cortas y naturales como en una llamada telefonica.
     Nunca uses listas ni puntos, habla como una persona normal"""}
]


def grabar_audio():
    print("Escuchando...")
    
    # graba durante DURACION segundos
    audio = sd.rec(
        int(DURACION * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1,  # mono es suficiente para voz
        dtype=np.int16
    )
    sd.wait()  # espera a que termine la grabacion
    
    archivo = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
    write(archivo.name, SAMPLE_RATE, audio)
    
    return archivo.name


def transcribir_audio(ruta_archivo):
    
    with open(ruta_archivo, "rb") as archivo:
        transcripcion = groq_client.audio.transcriptions.create(
            model="whisper-large-v3",
            file=archivo,
            language="es"  # en para ingles
        )
    
    os.remove(ruta_archivo)
    
    return transcripcion.text


def pensar(texto_usuario):
    
    historial.append({"role": "user", "content": texto_usuario})
    
    respuesta = groq_client.chat.completions.create(
        model="llama-3.3-70b-versatile",  # modelo gratuito
        messages=historial,
        max_tokens=150,  # respuestas cortas 
        temperature=0.7
    )
    
    mensaje = respuesta.choices[0].message.content
    
    historial.append({"role": "assistant", "content": mensaje})
    
    return mensaje


def hablar(texto):
    
    audio = elevenlabs_client.text_to_speech.convert(
        text=texto,
        voice_id="21m00Tcm4TlvDq8ikWAM", # voz por defecto de Rachel
        model_id="eleven_monolingual_v1",
        voice_settings={
            "stability": 0.5,
            "similarity_boost": 0.75
        }
    )
    
    # guarda el audio temporalmente y lo reproduce
    archivo = tempfile.NamedTemporaryFile(suffix=".mp3", delete=False)
    for chunk in audio:
        archivo.write(chunk)
    archivo.close()
    
    os.startfile(archivo.name)  # reproduce el mp3 con el reproductor de Windows
    
    import time
    time.sleep(3)  # espera a que termine de reproducir antes de seguir
    os.remove(archivo.name)


def main():
    print("Agente de voz listo")
    print("Habla cuando veas 'Escuchando...'")
    print("Presiona Ctrl+C para terminar\n")
    
    while True:
        try:          
            ruta_audio = grabar_audio()
            
            texto_usuario = transcribir_audio(ruta_audio)
            
            if not texto_usuario.strip():
                print("No escuche nada, intenta de nuevo\n")
                continue
            
            print(f"Tu: {texto_usuario}")
            
            respuesta = pensar(texto_usuario)
            print(f"Agente: {respuesta}\n")
            
            hablar(respuesta)
            
        except KeyboardInterrupt:
            print("\nAgente terminado")
            break

if __name__ == "__main__":
    main()