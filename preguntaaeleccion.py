# Empezamos en 0.0 para ir acumulando los aciertos
puntaje_total = 0.0
print("¡Bienvenido a la Trivia de Cine!")
print("Responde correctamente para obtener el mejor puntaje.\n")
# PREGUNTA 1
print("1. ¿Quién dirigió la película 'Oppenheimer'?")
print("- Steven Spielberg")
print("- Christopher Nolan")
print("- Quentin Tarantino")
print("- Martin Scorsese")
res1 = input("Tu respuesta: ").lower()
# Validación Pregunta 1
if res1 == "christopher nolan" or res1 == "nolan":
    puntaje_total = puntaje_total + 2.0
    print("¡Correcto! +2.0 puntos.")
else:
    print("Incorrecto. Era Christopher Nolan.")
print("-" * 30)
# PREGUNTA 2
print("2. ¿Cuál es la película con mayor recaudación de la historia?")
print("- Titanic")
print("- Avatar")
print("- Avengers: Endgame")
print("- Star Wars: Episode VII")
res2 = input("Tu respuesta: ").lower()
# Validación Pregunta 2
if res2 == "avatar":
    puntaje_total = puntaje_total + 2.0
    print("¡Correcto! +2.0 puntos.")
else:
    print("Incorrecto. La respuesta es Avatar.")
print("-" * 30)
# PREGUNTA 3
print("3. ¿En qué película de Disney aparece el personaje 'Simba'?")
print("- Aladdín")
print("- Mulan")
print("- El Rey León")
print("- Tarzán")
res3 = input("Tu respuesta: ").lower()
# Validación Pregunta 3
if res3 == "el rey león" or res3 == "el rey leon" or res3 == "rey leon":
    puntaje_total = puntaje_total + 2.0
    print("¡Correcto! +2.0 puntos.")
else:
    print("Incorrecto. Era El Rey León.")
# RESULTADOS Y ESCALA DE NOTAS
print("\n" + "="*30)
print("PUNTAJE FINAL:", puntaje_total)
# Determinamos la nota/escala según el puntaje obtenido
if puntaje_total == 6.0:
    nota = "Excelente (7.0) - ¡Eres un experto cinéfilo!"
elif puntaje_total == 4.0:
    nota = "Bueno (5.0) - Tienes buen conocimiento."
elif puntaje_total == 2.0:
    nota = "Suficiente (3.5) - Te falta ver más cine."
else:
    nota = "Insuficiente (1.0) - Necesitas una maratón de películas."
# Salida final de la nota
print("EQUIVALENCIA:", nota)
print("="*30)