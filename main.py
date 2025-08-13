from google import genai
import os



gemini_api_key = os.getenv("GEMINI_API_KEY")
print(F"la clave es  : {gemini_api_key}")

if gemini_api_key == '':
    print("No se encontró la clave ❌")
else:
    print("La clave existe ✅")
    client = genai.Client(api_key=gemini_api_key)
    print("Conectando con geminis...")

    pront = "Puedes decirme que tipo de IA eres? Y ¿Puedes darme un ejemplo de lo que puedes hacer?"
    print(pront)

    response = client.models.generate_content( model="gemini-2.5-flash", contents=pront )
    print("Respuesta de IA:")
    print(response.text)
    

