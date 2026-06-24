import pygame
import time
import sys

# ==============================
# 🎶 CONFIGURACIÓN
# ==============================
CANCION = "vete.mp3"  # coloca aquí el nombre del archivo
LETRA = [
    "Baby, ¿que no ves que estoy sufriendo y que a ti te importa na?",
    "Baby, vete ya",
    "Quiero confiar",
    "Y no enamorarme, yeah",
    "Esa baby está acostumbrada a ser de capos",
    "Y yo aquí sigo queriendo, anotando sus datos",
    "Ya déjate ver, déjame intentar, déjame llegar",
    "Tú tienes la base y tu cuerpo es un arte que voy a pintar",
    "Baby, te voy a pintar",
    "Cierro los ojos y aún te veo, mai",
    "Tus labios y esa forma de mirar",
    "Tus ojos rojos, sé que piden más",
    "Tú solo déjate por mí llevar",
    "Vamos en un viaje que no hay final",
    "No te preocupes que ya llegará",
    "Solo de mi lado no te vayas",
    "¿Que ya no ves que me tienes mal?",
    "Baby, ¿qué no ves que estoy sufriendo y que a ti te importa na?",
    "Baby, vete ya",
    "Que quiero confiar",
    "Y no enamorarme, yeah, yeah",
    "Solo quiero más de ti",
    "Ya no tardes, ven aquí",
    "Sigo en espera",
    "Y tú de fiesta por ahí",
    "Sabes que todo te di",
    "Que sí lo intenté y en OnlyFans te vi",
    "Ya sé que no eres para mí",
    "Solo eres una más y tú no eras así",
    "Mi corazón se me rompe",
    "Cuando te vea con ese torpe",
    "Voy a estar conforme",
    "Hasta que le pegue unos golpes",
    "Ya no te preocupes",
    "Ya no quiero que me chupes (no, no, no)",
    "Te doy amor y lo escupes (oh)",
    "Para cuando me ocupes",
    "Voy a estar en las nubes",
    "Viendo cómo el humo sube",
    "Recordando que te tuve",
    "Y te cancelé como el Uber",
    "Me juraste amor forever",
    "Pero todos mis amigos te encontraban en el Tinder",
    "Todos saben que finges",
    "Que no te compliques",
    "Perdón que te critique",
    "Esto es pa que te ubiques",
    "Y ya no me lo expliques, girl",
    "Quiero y no puedo y si puedo no debo",
    "Aunque a tu lado sienta que me elevo",
    "Si estás conmigo tus mieles las bebo",
    "Me pones bien mal y eso no es nada nuevo",
    "Soy bipolar porque te odio y te quiero",
    "Me pones al cien y me dejas en cero",
    "Pongo el corazón y tú solo pones peros",
    "Pa ti soy solo una opción y pa mí eres primero",
    "Esa baby está acostumbrada a ser de capos",
    "Y yo aquí sigo queriendo, anotando sus datos",
    "Ya déjate ver, déjame intentar, déjame llegar",
    "Tú tienes la base, tu cuerpo es un arte que voy a pintar",
    "Baby, te voy a pintar",
    "Cierro los ojos y aún te veo, mai",
    "Tus labios y esa forma de mirar",
    "Tus ojos rojos, sé que piden más",
    "Tú solo déjate por mí llevar",
    "Vamos en un viaje que no hay final",
    "No te preocupes que ya llegará",
    "Solo de mi lado no te vayas",
    "Nadie quiere enamorarse, baby",
    "Más bien es difícil",
    "Alemán",
    "Junior H, Junior H, Junior H, yeh",
    "Krizous",
    "Krizous",
],

# ==============================
# 🎤 FUNCIÓN: sincronizar letra
# ==============================
def sincronizar(letras):
    pygame.mixer.init()
    pygame.mixer.music.load(CANCION)
    input("\nPresiona ENTER para iniciar la reproducción y sincronizar...\n")
    pygame.mixer.music.play()

    inicio = time.time()
    tiempos = []

    print("🎧 Escucha y presiona ENTER cuando empiece cada línea:\n")

    for linea in letras:
        input(f"➡️  '{linea[:25]}...'  → presiona ENTER ahora: ")
        momento = round(time.time() - inicio, 2)
        tiempos.append((linea, momento))
        print(f"⏱️ Guardado: {momento}s\n")

    pygame.mixer.music.stop()
    print("\n✅ Sincronización completada.\n")
    print("=== RESULTADO COPIA ESTO ABAJO ===")
    for linea, segundo in tiempos:
        print(f'("{linea}", {segundo}),')

    return tiempos

# ==============================
# 🎬 FUNCIÓN: reproducir karaoke
# ==============================
def reproducir_karaoke(tiempos):
    pygame.mixer.init()
    pygame.mixer.music.load(CANCION)
    pygame.mixer.music.play()

    inicio = time.time()
    print("\n🎤 Karaoke iniciando...\n")

    for texto, segundo in tiempos:
        while time.time() - inicio < segundo:
            time.sleep(0.01)
        for c in texto:
            sys.stdout.write(c)
            sys.stdout.flush()
            time.sleep(0.05)  # velocidad de escritura
        print()  # salto de línea

    while pygame.mixer.music.get_busy():
        time.sleep(0.5)

    print("\n🎉 ¡Fin del karaoke! 🎉")

# ==============================
# 🚀 PROGRAMA PRINCIPAL
# ==============================
if __name__ == "__main__":
    print("🎶 BIENVENIDO AL KARAOKE PYTHON 🎶\n")
    print("1️⃣  Sincronizar letra")
    print("2️⃣  Reproducir karaoke (ya sincronizado)\n")

    opcion = input("Elige una opción (1 o 2): ")

    if opcion == "1":
        tiempos = sincronizar(LETRA)
        print("\nCopia los tiempos impresos y pégalos en el código donde dice TIEMPOS.")
    elif opcion == "2":
        # 👇 Pega aquí los tiempos ya sincronizados del paso anterior
        TIEMPOS = [
            ("🎵 Despacito", 0.0),
            ("Quiero respirar tu cuello despacito", 2.7),
            ("Deja que te diga cosas al oído", 5.9),
            ("Para que te acuerdes si no estás conmigo 🎶", 9.3)
        ]
        reproducir_karaoke(TIEMPOS)
    else:
        print("❌ Opción no válida.")
