import time

def iniciar_2026():
    print("\n⚡ CARGANDO PROTOCOLO DE MENTALIDAD...\n")

    RECORDATORIO = [
        "1. El éxito no es un booleano (True/False),\n   es un bucle 'while' que requiere persistencia.",
        
        "2. Los errores (Exceptions) no son fracasos,\n   son solo manejo de flujo. Catch, Handle & Continue.",
        
        "3. Nunca dejes de aprender (Update).\n   El mundo se actualiza diario, tu cerebro también."
    ]

    for regla in RECORDATORIO:
        print(f" {regla}\n")
        time.sleep(1.5)

    print("SISTEMA 2026 LISTO. ¡A ROMPERLA! 🐍")

if __name__ == "__main__":
    iniciar_2026()
