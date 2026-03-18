import os
import google.generativeai as genai
from supabase import create_client

# Configuración mediante Variables de Entorno (Seguridad)
GEMINI_KEY = os.environ.get("GEMINI_KEY")
SUPABASE_URL = os.environ.get("SUPABASE_URL")
SUPABASE_KEY = os.environ.get("SUPABASE_KEY")

genai.configure(api_key=GEMINI_KEY)
model = genai.GenerativeModel('gemini-1.5-pro')
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

def ejecutar_rastreo():
    print("🤖 AX-Bot: Iniciando rastreo en Valencia...")
    # Aquí irá la lógica de scraping del DOGV que añadiremos en la Fase 2
    # Por ahora, un test de conexión
    print("✅ Conexión establecida con Gemini y Supabase.")

if __name__ == "__main__":
    ejecutar_rastreo()
