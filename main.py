"""
PROTOTIPO ESTILO FNaF 4 - Point & Click 2D en habitación (VERSIÓN COMPLETA REFINADA CON 8 NOCHES, EXTRAS Y CHEATS)
=============================================================================================================
"""

import os
import sys
import random
import pygame

# =========================================================
# FUNCIÓN PARA RESOLVER RUTAS (ESENCIAL PARA EL .EXE)
# =========================================================
def resource_path(relative_path):
    """ Obtiene la ruta absoluta al recurso, funciona para dev y para PyInstaller """
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

# =========================================================
# CONFIGURACIÓN DEL JUEGO (1280 x 720 HD)
# =========================================================
ANCHO, ALTO = 1280, 720
FPS = 60

NOCHES_TOTALES = 8
SEGUNDOS_POR_NOCHE = 60.0                     # 1 minuto exacto por noche
SEGUNDOS_POR_HORA = SEGUNDOS_POR_NOCHE / 6.0  # 10 segundos = 1 hora dentro del juego

DISTANCIA_INICIAL = 100.0
VELOCIDAD_BASE = 8.0                          # Velocidad del enemigo
SEGUNDOS_PARA_AHUYENTAR = 1.3                 # Tiempo con puerta cerrada para ahuyentar
ENFRIAMIENTO_TRAS_ESPANTAR = 5.0              # Segundos de paz al ahuyentar
TIEMPO_MAX_PUERTA_ABIERTA = 4.5              # Segundos sin cerrar la puerta en la cara = Jumpscare

AMENAZA_ARMARIO_BASE = 3.5                    # Crecimiento de amenaza armario
AMENAZA_CAMA_BASE = 3.0                       # Crecimiento de amenaza cama
ALIVIO_LINTERNA = 50.0                        # Cuánto reduce la linterna la amenaza
DURACION_JUMPSCARE = 1.8                      # Segundos de jumpscare antes de pasar a GAME OVER

PROGRESO_FILE = "save.data"

# Rutas de Imágenes
RUTA_MENU = os.path.join("assets", "sprites", "menu.png")
RUTA_FONDO = os.path.join("assets", "sprites", "fondo.png")
RUTA_GAME_OVER = os.path.join("assets", "sprites", "game_over.png")
RUTA_GAME_OVER_NIGHTMARE = os.path.join("assets", "sprites", "game_over_nightmare.png")
RUTA_VICTORIA = os.path.join("assets", "sprites", "victoria.png")
RUTA_ESTRELLA = os.path.join("assets", "sprites", "estrella.png")

RUTA_PUERTA_IZQ = os.path.join("assets", "sprites", "puerta_izq.png")
RUTA_PUERTA_IZQ_ENEMIGO = os.path.join("assets", "sprites", "puerta_izq_enemigo.png")
RUTA_PUERTA_IZQ_ENEMIGO_NM = os.path.join("assets", "sprites", "puerta_izq_enemigo_nightmare.png")
RUTA_PUERTA_IZQ_YENDOSE = os.path.join("assets", "sprites", "puerta_izq_yendose.png")
RUTA_PUERTA_IZQ_YENDOSE_NM = os.path.join("assets", "sprites", "puerta_izq_yendose_nightmare.png")
RUTA_PUERTA_IZQ_CERRADA = os.path.join("assets", "sprites", "puerta_izq_cerrada.png")

RUTA_PUERTA_DER = os.path.join("assets", "sprites", "puerta_der.png")
RUTA_PUERTA_DER_ENEMIGO = os.path.join("assets", "sprites", "puerta_der_enemigo.png")
RUTA_PUERTA_DER_ENEMIGO_NM = os.path.join("assets", "sprites", "puerta_der_enemigo_nightmare.png")
RUTA_PUERTA_DER_YENDOSE = os.path.join("assets", "sprites", "puerta_der_yendose.png")
RUTA_PUERTA_DER_YENDOSE_NM = os.path.join("assets", "sprites", "puerta_der_yendose_nightmare.png")
RUTA_PUERTA_DER_CERRADA = os.path.join("assets", "sprites", "puerta_der_cerrada.png")

RUTA_ARMARIO_BASE = os.path.join("assets", "sprites", "armario.png")
RUTA_CAMA_BASE = os.path.join("assets", "sprites", "cama.png")

RUTA_JUMPSCARE_BASE = os.path.join("assets", "sprites", "jumpscare")
RUTA_JUMPSCARE_NM_STATIC = os.path.join("assets", "sprites", "jumpscare_nightmare.png")

# Modelos y Extras solicitados
RUTA_IGGY = os.path.join("assets", "sprites", "iggy.png")
RUTA_NIGHTMARE_IGGY = os.path.join("assets", "sprites", "nightmare_iggy.png")

# Rutas de Audios
RUTA_MUSICA_MENU = os.path.join("assets", "sounds", "musica_menu.wav")
RUTA_MUSICA_VICTORIA = os.path.join("assets", "sounds", "musica_victoria.wav")
RUTA_RESPIRACION = os.path.join("assets", "sounds", "respiracion.wav")
RUTA_PASOS = os.path.join("assets", "sounds", "pasos.wav")
RUTA_SE_FUE = os.path.join("assets", "sounds", "se_fue.wav")
RUTA_GOLPE_FALSO = os.path.join("assets", "sounds", "golpe_falso.wav")
RUTA_JUMPSCARE = os.path.join("assets", "sounds", "jumpscare.wav")
RUTA_JUMPSCARE_NM = os.path.join("assets", "sounds", "jumpscare_nightmare.wav")
RUTA_LUZ = os.path.join("assets", "sounds", "luz.wav")
RUTA_PUERTA = os.path.join("assets", "sounds", "puerta.wav")
RUTA_MOVERSE = os.path.join("assets", "sounds", "moverse.wav")

# Colores y Estilos UI
COLOR_FONDO = (15, 13, 18)
COLOR_PANEL = (28, 24, 34)
COLOR_TEXTO = (235, 235, 240)
COLOR_TENUE = (130, 125, 140)
COLOR_PUERTA_CERRADA = (140, 85, 55)
COLOR_ALERTA = (220, 45, 45)
COLOR_BARRA = (55, 55, 65)
COLOR_OK = (65, 165, 95)
COLOR_RELOJ_BG = (0, 0, 0, 180)

# =========================================================
# VISTAS, BOTONES Y HOTSPOTS INTERACTIVOS
# =========================================================
VISTAS = ["CENTER", "LEFT_DOOR", "RIGHT_DOOR", "CLOSET", "BED"]
ETIQUETAS = {
    "CENTER": "Centro",
    "LEFT_DOOR": "Puerta Izq",
    "RIGHT_DOOR": "Puerta Der",
    "CLOSET": "Armario",
    "BED": "Cama",
}

BARRA_Y = ALTO - 65
ANCHO_BOTON = ANCHO // len(VISTAS)
BOTONES_NAVEGACION = {
    nombre: pygame.Rect(i * ANCHO_BOTON + 8, BARRA_Y + 8, ANCHO_BOTON - 16, 48)
    for i, nombre in enumerate(VISTAS)
}

BOTON_VOLVER_CENTRO = pygame.Rect(ANCHO // 2 - 150, ALTO - 125, 300, 48)

BOTON_JUGAR = pygame.Rect(ANCHO // 2 - 150, ALTO // 2 + 10, 300, 50)
BOTON_NOCHES = pygame.Rect(ANCHO // 2 - 150, ALTO // 2 + 70, 300, 45)
BOTON_EXTRAS = pygame.Rect(ANCHO // 2 - 150, ALTO // 2 + 125, 300, 45)
BOTON_CHEATS = pygame.Rect(ANCHO // 2 - 180, ALTO // 2 + 180, 360, 45)

HOTSPOTS_CENTRO = {
    "LEFT_DOOR": pygame.Rect(40, 80, 220, 500),
    "RIGHT_DOOR": pygame.Rect(ANCHO - 260, 80, 220, 500),
    "CLOSET": pygame.Rect(ANCHO // 2 - 140, 120, 280, 310),
    "BED": pygame.Rect(ANCHO // 2 - 210, 450, 420, 180),
}

# =========================================================
# FUNCIONES AUXILIARES DE CARGA (CON RESOURCE_PATH)
# =========================================================
def cargar_imagen(ruta, ancho=None, alto=None):
    ruta_abs = resource_path(ruta)
    if not os.path.exists(ruta_abs):
        return None
    try:
        img = pygame.image.load(ruta_abs).convert_alpha()
        if ancho and alto:
            img = pygame.transform.scale(img, (ancho, alto))
        return img
    except pygame.error:
        return None

def cargar_sonido(ruta):
    ruta_abs = resource_path(ruta)
    if not os.path.exists(ruta_abs):
        return None
    try:
        return pygame.mixer.Sound(ruta_abs)
    except pygame.error:
        return None


class Game:
    def __init__(self):
        pygame.init()
        try:
            pygame.mixer.init()
            self.canal_musica = pygame.mixer.Channel(0)
            self.canal_resp = pygame.mixer.Channel(1)
            self.canal_pasos = pygame.mixer.Channel(2)
            self.canal_fx = pygame.mixer.Channel(3)
            self.canal_jumpscare = pygame.mixer.Channel(4)
        except pygame.error:
            self.canal_musica = None
            self.canal_resp = None
            self.canal_pasos = None
            self.canal_fx = None
            self.canal_jumpscare = None

        self.pantalla = pygame.display.set_mode((ANCHO, ALTO))
        pygame.display.set_caption("FNaF 4 Prototype - 8 Noches & Extras (HD)")
        self.reloj = pygame.time.Clock()

        self.f_titulo = pygame.font.SysFont("Consolas", 42, bold=True)
        self.f_normal = pygame.font.SysFont("Consolas", 24)
        self.f_chico = pygame.font.SysFont("Consolas", 16)

        # --- Carga de Sonidos ---
        self.snd_musica_menu = cargar_sonido(RUTA_MUSICA_MENU)
        self.snd_musica_victoria = cargar_sonido(RUTA_MUSICA_VICTORIA)
        self.snd_respiracion = cargar_sonido(RUTA_RESPIRACION)
        self.snd_pasos = cargar_sonido(RUTA_PASOS)
        self.snd_se_fue = cargar_sonido(RUTA_SE_FUE)
        self.snd_golpe_falso = cargar_sonido(RUTA_GOLPE_FALSO)
        self.snd_jumpscare = cargar_sonido(RUTA_JUMPSCARE)
        self.snd_jumpscare_nm = cargar_sonido(RUTA_JUMPSCARE_NM)
        self.snd_luz = cargar_sonido(RUTA_LUZ)
        self.snd_puerta = cargar_sonido(RUTA_PUERTA)
        self.snd_moverse = cargar_sonido(RUTA_MOVERSE)

        # --- Carga de Sprites de Fondo, Menú y Fin ---
        self.img_menu = cargar_imagen(RUTA_MENU, ANCHO, ALTO)
        self.img_fondo = cargar_imagen(RUTA_FONDO, ANCHO, ALTO)
        self.img_game_over = cargar_imagen(RUTA_GAME_OVER, ANCHO, ALTO)
        self.img_game_over_nm = cargar_imagen(RUTA_GAME_OVER_NIGHTMARE, ANCHO, ALTO)
        self.img_victoria = cargar_imagen(RUTA_VICTORIA, ANCHO, ALTO)
        self.img_estrella = cargar_imagen(RUTA_ESTRELLA, 64, 64)

        # --- Modelos Extras ---
        self.img_iggy = cargar_imagen(RUTA_IGGY, 350, 500)
        self.img_nightmare_iggy = cargar_imagen(RUTA_NIGHTMARE_IGGY, 350, 500)

        # --- Puerta Izquierda ---
        self.img_pi = cargar_imagen(RUTA_PUERTA_IZQ, 220, 500)
        self.img_pi_enemigo = cargar_imagen(RUTA_PUERTA_IZQ_ENEMIGO, 220, 500)
        self.img_pi_enemigo_nm = cargar_imagen(RUTA_PUERTA_IZQ_ENEMIGO_NM, 220, 500)
        self.img_pi_yendose = cargar_imagen(RUTA_PUERTA_IZQ_YENDOSE, 220, 500)
        self.img_pi_yendose_nm = cargar_imagen(RUTA_PUERTA_IZQ_YENDOSE_NM, 220, 500)
        self.img_pi_cerrada = cargar_imagen(RUTA_PUERTA_IZQ_CERRADA, 220, 500)

        # --- Puerta Derecha ---
        self.img_pd = cargar_imagen(RUTA_PUERTA_DER, 220, 500)
        self.img_pd_enemigo = cargar_imagen(RUTA_PUERTA_DER_ENEMIGO, 220, 500)
        self.img_pd_enemigo_nm = cargar_imagen(RUTA_PUERTA_DER_ENEMIGO_NM, 220, 500)
        self.img_pd_yendose = cargar_imagen(RUTA_PUERTA_DER_YENDOSE, 220, 500)
        self.img_pd_yendose_nm = cargar_imagen(RUTA_PUERTA_DER_YENDOSE_NM, 220, 500)
        self.img_pd_cerrada = cargar_imagen(RUTA_PUERTA_DER_CERRADA, 220, 500)

        # --- Armario y Cama (Normal y Nightmare) ---
        self.imgs_armario = [
            cargar_imagen(RUTA_ARMARIO_BASE, 280, 350),
            cargar_imagen(os.path.join("assets", "sprites", "armario_fase1.png"), 280, 350),
            cargar_imagen(os.path.join("assets", "sprites", "armario_fase2.png"), 280, 350),
            cargar_imagen(os.path.join("assets", "sprites", "armario_fase3.png"), 280, 350),
        ]
        self.imgs_armario_nm = [
            self.imgs_armario[0],
            cargar_imagen(os.path.join("assets", "sprites", "armario_fase1_nightmare.png"), 280, 350),
            cargar_imagen(os.path.join("assets", "sprites", "armario_fase2_nightmare.png"), 280, 350),
            cargar_imagen(os.path.join("assets", "sprites", "armario_fase3_nightmare.png"), 280, 350),
        ]

        self.imgs_cama = [
            cargar_imagen(RUTA_CAMA_BASE, 420, 220),
            cargar_imagen(os.path.join("assets", "sprites", "cama_fase1.png"), 420, 220),
            cargar_imagen(os.path.join("assets", "sprites", "cama_fase2.png"), 420, 220),
            cargar_imagen(os.path.join("assets", "sprites", "cama_fase3.png"), 420, 220),
        ]
        self.imgs_cama_nm = [
            self.imgs_cama[0],
            cargar_imagen(os.path.join("assets", "sprites", "cama_fase1_nightmare.png"), 420, 220),
            cargar_imagen(os.path.join("assets", "sprites", "cama_fase2_nightmare.png"), 420, 220),
            cargar_imagen(os.path.join("assets", "sprites", "cama_fase3_nightmare.png"), 420, 220),
        ]

        # --- Jumpscares ---
        self.imgs_jumpscare = [
            cargar_imagen(f"{RUTA_JUMPSCARE_BASE}_{i}.png", ANCHO, ALTO) for i in range(1, 4)
        ]
        # Jumpscare Nightmare estático solicitado: jumpscare_nightmare.png
        self.img_jumpscare_nm_static = cargar_imagen(RUTA_JUMPSCARE_NM_STATIC, ANCHO, ALTO)

        self.jumpscare_frame = 0
        self.jumpscare_timer = 0.0
        self.jumpscare_total = 0.0
        self.jumpscare_frame_dur = 0.09

        # Barras de armario y cama ocultas por defecto (se activan con cheats / alertas)
        self.alertas_activas = False
        self.click_navegacion = False
        self.estado = "MENU"
        self.noche_actual = 1
        self.noche_seleccionada = 1
        self.motivo_muerte = ""
        self.juego_completado = self.cargar_progreso()

        # Variables para el menú de Extras
        self.extras_indice = 0
        self.lista_extras = [
            ("Modelo: Iggy", self.img_iggy),
            ("Modelo: Nightmare Iggy", self.img_nightmare_iggy),
            ("Jumpscare Normal", self.imgs_jumpscare[0] if self.imgs_jumpscare else None),
            ("Jumpscare Nightmare", self.img_jumpscare_nm_static),
            ("Game Over Normal", self.img_game_over),
            ("Game Over Nightmare", self.img_game_over_nm),
            ("Pantalla Victoria", self.img_victoria),
        ]

        self.reset_noche()

    def cargar_progreso(self):
        try:
            if os.path.exists(PROGRESO_FILE):
                with open(PROGRESO_FILE, "r") as f:
                    return f.read().strip() == "COMPLETED"
        except Exception:
            pass
        return False

    def guardar_progreso(self):
        try:
            with open(PROGRESO_FILE, "w") as f:
                f.write("COMPLETED")
            self.juego_completado = True
        except Exception:
            pass

    def reset_noche(self):
        self.tiempo_noche = 0.0
        self.vista = "CENTER"
        self.puerta_cerrada = False
        self.linterna = False
        self.click_navegacion = False

        self.enemigos = {
            "LEFT_DOOR": self.nuevo_enemigo(),
            "RIGHT_DOOR": self.nuevo_enemigo(),
        }
        self.tiempo_puerta_abierta = {"LEFT_DOOR": 0.0, "RIGHT_DOOR": 0.0}
        self.yendose_timer = {"LEFT_DOOR": 0.0, "RIGHT_DOOR": 0.0}

        self.es_modo_boss = (self.noche_actual >= 6)
        self.es_noche_8 = (self.noche_actual == 8)
        self.boss_posicion = "LEFT_DOOR"
        self.boss_timer_cambio = 4.0
        self.timer_golpe_falso = random.uniform(5.0, 9.0)

        self.amenaza_armario = 0.0
        self.amenaza_cama = 0.0

        self.parar_sonidos_juego()
        self.jumpscare_frame = 0
        self.jumpscare_timer = 0.0
        self.jumpscare_total = 0.0

    @staticmethod
    def nuevo_enemigo():
        return {
            "distancia": 100.0,
            "en_puerta": False,
            "tiempo_cerrado": 0.0,
            "enfriamiento": 0.0,
            "pasos_timer": 2.5,
        }

    def gestionar_musica(self):
        if self.estado in ("MENU", "MENU_NOCHES", "EXTRAS", "GAME_OVER"):
            if self.snd_musica_menu and self.canal_musica:
                if not self.canal_musica.get_busy():
                    self.canal_musica.play(self.snd_musica_menu, loops=-1)
        elif self.estado == "VICTORIA_TOTAL":
            if self.snd_musica_victoria and self.canal_musica:
                if not self.canal_musica.get_busy():
                    self.canal_musica.play(self.snd_musica_victoria, loops=-1)
        else:
            if self.canal_musica:
                self.canal_musica.stop()

    def parar_sonidos_juego(self):
        if self.canal_resp: self.canal_resp.stop()
        if self.canal_pasos: self.canal_pasos.stop()
        if self.canal_fx: self.canal_fx.stop()

    def reproducir_fx(self, sonido):
        if self.canal_fx and sonido:
            self.canal_fx.play(sonido)

    def pan(self, canal, lado):
        if lado == "LEFT_DOOR":
            canal.set_volume(1.0, 0.1)
        else:
            canal.set_volume(0.1, 1.0)

    def reproducir_pasos(self, lado):
        if not (self.canal_pasos and self.snd_pasos):
            return
        self.canal_pasos.stop()
        self.pan(self.canal_pasos, lado)
        self.canal_pasos.play(self.snd_pasos)

    def reproducir_se_fue(self, lado):
        if not self.canal_pasos:
            return
        self.canal_pasos.stop()
        snd = self.snd_se_fue or self.snd_pasos
        if not snd:
            return
        self.pan(self.canal_pasos, lado)
        self.canal_pasos.play(snd)

    def reproducir_golpe_falso(self):
        if not self.canal_pasos:
            return
        snd = self.snd_golpe_falso or self.snd_pasos
        if not snd:
            return
        self.pan(self.canal_pasos, random.choice(["LEFT_DOOR", "RIGHT_DOOR"]))
        self.canal_pasos.play(snd)

    def cambiar_vista(self, nueva):
        if self.vista != nueva:
            self.vista = nueva
            self.reproducir_fx(self.snd_moverse)
            self.click_navegacion = True
            self.linterna = False

    def siguiente_noche(self):
        if self.noche_actual >= NOCHES_TOTALES:
            self.estado = "VICTORIA_TOTAL"
            self.guardar_progreso()
            self.parar_sonidos_juego()
        else:
            self.noche_actual += 1
            self.estado = "NOCHE_SUPERADA"
            self.parar_sonidos_juego()

    def morir(self, motivo):
        self.estado = "JUMPSCARE"
        self.motivo_muerte = motivo
        self.parar_sonidos_juego()
        self.linterna = False
        self.puerta_cerrada = False
        self.jumpscare_frame = 0
        self.jumpscare_timer = 0.0
        self.jumpscare_total = 0.0

        if self.canal_jumpscare:
            if self.es_modo_boss and self.snd_jumpscare_nm:
                self.canal_jumpscare.play(self.snd_jumpscare_nm)
            elif self.snd_jumpscare:
                self.canal_jumpscare.play(self.snd_jumpscare)

    def leer_entrada(self):
        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                self.salir()

            if ev.type == pygame.MOUSEBUTTONUP and ev.button == 1:
                self.click_navegacion = False

            if ev.type == pygame.KEYDOWN:
                if ev.key == pygame.K_ESCAPE:
                    if self.estado in ("JUGANDO", "JUMPSCARE", "GAME_OVER", "NOCHE_SUPERADA", "VICTORIA_TOTAL"):
                        self.estado = "MENU"
                        self.parar_sonidos_juego()
                    elif self.estado in ("MENU_NOCHES", "EXTRAS"):
                        self.estado = "MENU"
                    else:
                        self.salir()

                if ev.key == pygame.K_r:
                    if self.estado in ("JUMPSCARE", "GAME_OVER", "NOCHE_SUPERADA"):
                        self.reset_noche()
                        self.estado = "JUGANDO"
                    elif self.estado == "VICTORIA_TOTAL":
                        self.estado = "MENU"

                if ev.key == pygame.K_m and self.estado in ("GAME_OVER", "JUMPSCARE", "VICTORIA_TOTAL"):
                    self.estado = "MENU"

            if ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1:
                mx, my = ev.pos

                if self.estado == "MENU":
                    if BOTON_JUGAR.collidepoint(mx, my):
                        self.noche_actual = 1
                        self.reset_noche()
                        self.estado = "JUGANDO"
                    elif BOTON_NOCHES.collidepoint(mx, my):
                        self.estado = "MENU_NOCHES"
                    elif BOTON_EXTRAS.collidepoint(mx, my):
                        self.estado = "EXTRAS"
                        self.extras_indice = 0
                    elif BOTON_CHEATS.collidepoint(mx, my):
                        self.alertas_activas = not self.alertas_activas

                elif self.estado == "MENU_NOCHES":
                    if BOTON_VOLVER_CENTRO.collidepoint(mx, my):
                        self.estado = "MENU"
                    else:
                        for i in range(1, NOCHES_TOTALES + 1):
                            # Organizar 8 noches en 2 filas o una cuadrícula limpia
                            fila = (i - 1) // 4
                            col = (i - 1) % 4
                            rect = pygame.Rect(ANCHO // 2 - 230 + col * 120, ALTO // 2 - 60 + fila * 80, 100, 60)
                            if rect.collidepoint(mx, my):
                                self.noche_actual = i
                                self.noche_seleccionada = i
                                self.reset_noche()
                                self.estado = "JUGANDO"
                                break

                elif self.estado == "EXTRAS":
                    # Botones de navegación de extras
                    btn_vol = pygame.Rect(ANCHO // 2 - 150, ALTO - 90, 300, 48)
                    btn_ant = pygame.Rect(ANCHO // 2 - 260, ALTO // 2 - 25, 80, 50)
                    btn_sig = pygame.Rect(ANCHO // 2 + 180, ALTO // 2 - 25, 80, 50)

                    if btn_vol.collidepoint(mx, my):
                        self.estado = "MENU"
                    elif btn_ant.collidepoint(mx, my):
                        self.extras_indice = (self.extras_indice - 1) % len(self.lista_extras)
                    elif btn_sig.collidepoint(mx, my):
                        self.extras_indice = (self.extras_indice + 1) % len(self.lista_extras)

                elif self.estado == "JUGANDO":
                    if self.vista != "CENTER" and BOTON_VOLVER_CENTRO.collidepoint(mx, my):
                        self.cambiar_vista("CENTER")
                        continue

                    if self.vista == "CENTER":
                        for destino, rect in HOTSPOTS_CENTRO.items():
                            if rect.collidepoint(mx, my):
                                self.cambiar_vista(destino)
                                break

                    for nombre, rect in BOTONES_NAVEGACION.items():
                        if rect.collidepoint(mx, my):
                            self.cambiar_vista(nombre)
                            break

        if self.estado != "JUGANDO":
            self.linterna = False
            self.puerta_cerrada = False
            return

        teclas = pygame.key.get_pressed()
        raton = pygame.mouse.get_pressed()
        _, my = pygame.mouse.get_pos()
        sobre_barra = my >= BARRA_Y

        for i, nombre in enumerate(VISTAS):
            if teclas[pygame.K_1 + i]:
                self.cambiar_vista(nombre)

        estaba_cerrada = self.puerta_cerrada
        estaba_luz = self.linterna

        self.puerta_cerrada = (
            teclas[pygame.K_LSHIFT] or teclas[pygame.K_RSHIFT] or raton[2]
        )

        if self.click_navegacion:
            self.linterna = False
        else:
            self.linterna = teclas[pygame.K_SPACE] or (raton[0] and not sobre_barra)

        if self.puerta_cerrada and not estaba_cerrada:
            self.reproducir_fx(self.snd_puerta)
        if self.linterna and not estaba_luz:
            self.reproducir_fx(self.snd_luz)

    def actualizar(self, dt):
        self.gestionar_musica()

        if self.estado == "JUMPSCARE":
            self.jumpscare_timer += dt
            self.jumpscare_total += dt
            if self.es_modo_boss:
                # Jumpscare estático en modo boss / nightmare
                pass
            else:
                if self.jumpscare_timer >= self.jumpscare_frame_dur:
                    self.jumpscare_timer = 0.0
                    if self.imgs_jumpscare:
                        self.jumpscare_frame = (self.jumpscare_frame + 1) % len(self.imgs_jumpscare)

            if self.jumpscare_total >= DURACION_JUMPSCARE:
                self.estado = "GAME_OVER"
            return

        if self.estado in ("GAME_OVER", "NOCHE_SUPERADA", "VICTORIA_TOTAL", "MENU", "MENU_NOCHES", "EXTRAS"):
            return

        if self.estado != "JUGANDO":
            return

        self.tiempo_noche += dt
        if self.tiempo_noche >= SEGUNDOS_POR_NOCHE:
            self.siguiente_noche()
            return

        for k in self.yendose_timer:
            if self.yendose_timer[k] > 0:
                self.yendose_timer[k] -= dt

        mult = 1.0 + (self.noche_actual - 1) * 0.45
        if self.es_noche_8:
            mult *= 1.45 # Noche 8 aún más rápida y difícil

        if self.es_modo_boss:
            self.actualizar_boss(dt)
        else:
            self.actualizar_puertas(dt, mult)

        if not self.es_modo_boss:
            self.amenaza_armario += AMENAZA_ARMARIO_BASE * mult * dt
            self.amenaza_cama += AMENAZA_CAMA_BASE * mult * dt

        if self.vista == "CLOSET":
            if self.linterna:
                self.amenaza_armario -= ALIVIO_LINTERNA * dt
            if self.puerta_cerrada:
                self.amenaza_armario -= ALIVIO_LINTERNA * 0.6 * dt

        if self.vista == "BED" and self.linterna:
            self.amenaza_cama -= ALIVIO_LINTERNA * dt

        self.amenaza_armario = max(0.0, min(100.0, self.amenaza_armario))
        self.amenaza_cama = max(0.0, min(100.0, self.amenaza_cama))

        if self.amenaza_armario >= 100:
            self.morir("Algo salió del armario.")
            return
        if self.amenaza_cama >= 100:
            self.morir("Te agarraron desde la cama.")
            return

        respira = (self.vista in self.enemigos and self.enemigos[self.vista]["en_puerta"])
        if respira and self.canal_resp and self.snd_respiracion:
            if not self.canal_resp.get_busy():
                self.canal_resp.play(self.snd_respiracion, loops=-1)
            self.pan(self.canal_resp, self.vista)
        else:
            if self.canal_resp:
                self.canal_resp.stop()

    def actualizar_puertas(self, dt, mult):
        for nombre, e in self.enemigos.items():
            if e["enfriamiento"] > 0:
                e["enfriamiento"] -= dt
                continue

            mirando = (self.vista == nombre)

            if e["en_puerta"]:
                if mirando and not self.puerta_cerrada:
                    self.tiempo_puerta_abierta[nombre] += dt
                    limite_puerta = 1.2 if self.es_noche_8 else TIEMPO_MAX_PUERTA_ABIERTA
                    if self.tiempo_puerta_abierta[nombre] >= limite_puerta:
                        self.morir("Tardaste demasiado en cerrar la puerta.")
                        return
                else:
                    self.tiempo_puerta_abierta[nombre] = 0.0

                if mirando and self.linterna:
                    self.morir("Le prendiste la linterna al que estaba pegado a la puerta.")
                    return

                if mirando and self.puerta_cerrada:
                    e["tiempo_cerrado"] += dt
                    if e["tiempo_cerrado"] >= SEGUNDOS_PARA_AHUYENTAR:
                        self.ahuyentar(nombre)
                else:
                    e["tiempo_cerrado"] = 0.0

            else:
                e["distancia"] -= VELOCIDAD_BASE * mult * dt

                if e["distancia"] <= 0:
                    e["distancia"] = 0.0
                    e["en_puerta"] = True
                    e["tiempo_cerrado"] = 0.0
                    self.tiempo_puerta_abierta[nombre] = 0.0
                elif mirando and self.linterna:
                    self.ahuyentar(nombre)
                elif e["distancia"] < 80:
                    e["pasos_timer"] -= dt
                    if e["pasos_timer"] <= 0:
                        self.reproducir_pasos(nombre)
                        e["pasos_timer"] = 3.0 / mult

    def actualizar_boss(self, dt):
        self.timer_golpe_falso -= dt
        if self.timer_golpe_falso <= 0:
            self.timer_golpe_falso = random.uniform(6.0, 11.0)
            self.reproducir_golpe_falso()

        self.boss_timer_cambio -= dt
        if self.boss_timer_cambio <= 0:
            opciones = [p for p in VISTAS if p != "CENTER" and p != self.boss_posicion]
            self.boss_posicion = random.choice(opciones)
            if self.noche_actual == 6:
                self.boss_timer_cambio = 3.5
            elif self.noche_actual == 7:
                self.boss_timer_cambio = 2.5
            else: # Noche 8 (Extreme Nightmare)
                self.boss_timer_cambio = 1.8

            for k in self.enemigos:
                self.enemigos[k]["en_puerta"] = False
            if "DOOR" in self.boss_posicion:
                self.enemigos[self.boss_posicion]["en_puerta"] = True
                self.reproducir_pasos(self.boss_posicion)

        # Si se mete al armario o a la cama:
        # Ahora llena hasta el 100% en el tiempo que antes llenaba hasta 50% (es decir, velocidad doble)
        # y si llega a 100% o si se queda ahí, te mata.
        if self.noche_actual == 6:
            limite_puerta = 2.5
            factor_boss = 4.0
        elif self.noche_actual == 7:
            limite_puerta = 1.8
            factor_boss = 6.0
        else: # Noche 8
            limite_puerta = 1.0
            factor_boss = 10.0 # Más rápido, letal

        if "DOOR" in self.boss_posicion:
            p = self.boss_posicion
            mirando = (self.vista == p)

            if mirando and not self.puerta_cerrada:
                self.tiempo_puerta_abierta[p] += dt
                if self.tiempo_puerta_abierta[p] >= limite_puerta:
                    self.morir(f"Nightmare te atrapó en la {ETIQUETAS[p]} por no cerrar.")
                    return
            else:
                self.tiempo_puerta_abierta[p] = 0.0

            if mirando and self.linterna:
                self.morir(f"Le prendiste la luz a Nightmare en la {ETIQUETAS[p]}.")
                return

            if mirando and self.puerta_cerrada:
                self.enemigos[p]["tiempo_cerrado"] += dt
                if self.enemigos[p]["tiempo_cerrado"] >= 1.0:
                    self.ahuyentar(p)
                    self.boss_timer_cambio = 0.1

        elif self.boss_posicion == "CLOSET":
            # Llena el doble de rápido para llegar al 100% y matarte
            self.amenaza_armario += AMENAZA_ARMARIO_BASE * factor_boss * 2.0 * dt
        elif self.boss_posicion == "BED":
            # Llena el doble de rápido para llegar al 100% y matarte
            self.amenaza_cama += AMENAZA_CAMA_BASE * factor_boss * 2.0 * dt

    def ahuyentar(self, nombre):
        e = self.enemigos[nombre]
        e["distancia"] = 100.0
        e["en_puerta"] = False
        e["tiempo_cerrado"] = 0.0
        e["enfriamiento"] = ENFRIAMIENTO_TRAS_ESPANTAR
        e["pasos_timer"] = 3.0
        self.tiempo_puerta_abierta[nombre] = 0.0
        self.yendose_timer[nombre] = 1.2
        self.reproducir_se_fue(nombre)

    # -----------------------------------------------------
    # DIBUJO Y RENDERIZADO
    # -----------------------------------------------------
    def texto_centrado(self, texto, centro, fuente, color=COLOR_TEXTO):
        sup = fuente.render(texto, True, color)
        self.pantalla.blit(sup, sup.get_rect(center=centro))

    def texto_esquina(self, texto, fuente, x, y, color=COLOR_TEXTO, bg=COLOR_RELOJ_BG):
        sup = fuente.render(texto, True, color)
        rect = sup.get_rect(topleft=(x, y))
        if bg:
            s = pygame.Surface((rect.width + 16, rect.height + 10), pygame.SRCALPHA)
            s.fill(bg)
            self.pantalla.blit(s, (x - 8, y - 5))
        self.pantalla.blit(sup, rect)

    def hora_actual(self):
        horas = ["12", "1", "2", "3", "4", "5", "6"]
        idx = min(6, int(self.tiempo_noche // SEGUNDOS_POR_HORA))
        return horas[idx]

    def sprite_fase(self, lista_normal, lista_nm, porcentaje):
        idx = min(3, int(porcentaje // 25))
        lista = lista_nm if self.es_modo_boss else lista_normal
        for i in range(idx, -1, -1):
            if i < len(lista) and lista[i] is not None:
                return lista[i]
        return None

    def sprite_puerta_enemigo(self, lado):
        if lado == "LEFT_DOOR":
            if self.es_modo_boss and self.img_pi_enemigo_nm:
                return self.img_pi_enemigo_nm
            return self.img_pi_enemigo
        if self.es_modo_boss and self.img_pd_enemigo_nm:
            return self.img_pd_enemigo_nm
        return self.img_pd_enemigo

    def sprite_puerta_yendose(self, lado):
        if lado == "LEFT_DOOR":
            if self.es_modo_boss and self.img_pi_yendose_nm:
                return self.img_pi_yendose_nm
            return self.img_pi_yendose
        if self.es_modo_boss and self.img_pd_yendose_nm:
            return self.img_pd_yendose_nm
        return self.img_pd_yendose

    def linterna_transparente(self, centro, radio):
        s = pygame.Surface((radio * 2, radio * 2), pygame.SRCALPHA)
        pygame.draw.circle(s, (255, 240, 150, 110), (radio, radio), radio)
        pygame.draw.circle(s, (255, 255, 200, 150), (radio, radio), int(radio * 0.55))
        self.pantalla.blit(s, (centro[0] - radio, centro[1] - radio))

    def dibujar_menu(self):
        if self.img_menu:
            self.pantalla.blit(self.img_menu, (0, 0))
        else:
            self.pantalla.fill((10, 8, 15))
            self.texto_centrado("FIVE NIGHTS IN MY ROOM", (ANCHO // 2, ALTO // 3), self.f_titulo)

        pygame.draw.rect(self.pantalla, (45, 40, 58), BOTON_JUGAR, border_radius=10)
        pygame.draw.rect(self.pantalla, (120, 110, 140), BOTON_JUGAR, 2, border_radius=10)
        self.texto_centrado("JUGAR (Noche 1)", BOTON_JUGAR.center, self.f_normal)

        pygame.draw.rect(self.pantalla, (45, 40, 58), BOTON_NOCHES, border_radius=10)
        pygame.draw.rect(self.pantalla, (120, 110, 140), BOTON_NOCHES, 2, border_radius=10)
        self.texto_centrado("NOCHES", BOTON_NOCHES.center, self.f_normal)

        pygame.draw.rect(self.pantalla, (45, 40, 58), BOTON_EXTRAS, border_radius=10)
        pygame.draw.rect(self.pantalla, (120, 110, 140), BOTON_EXTRAS, 2, border_radius=10)
        self.texto_centrado("EXTRAS", BOTON_EXTRAS.center, self.f_normal)

        color_al = COLOR_OK if self.alertas_activas else COLOR_ALERTA
        pygame.draw.rect(self.pantalla, (28, 24, 36), BOTON_CHEATS, border_radius=10)
        pygame.draw.rect(self.pantalla, color_al, BOTON_CHEATS, 2, border_radius=10)
        self.texto_centrado(f"MODO CHEATS (Alertas/Barras): {'ON' if self.alertas_activas else 'OFF'}", BOTON_CHEATS.center, self.f_chico)

        if self.juego_completado and self.img_estrella:
            self.pantalla.blit(self.img_estrella, (ANCHO - 90, 20))

        self.texto_centrado("Haz clic en JUGAR para comenzar la Noche", (ANCHO // 2, ALTO - 35), self.f_chico, COLOR_TENUE)

    def dibujar_menu_noches(self):
        self.pantalla.fill((12, 10, 14))
        self.texto_centrado("SELECCIONAR NOCHE (1-8)", (ANCHO // 2, 100), self.f_titulo)

        pygame.draw.rect(self.pantalla, (28, 24, 36), BOTON_VOLVER_CENTRO, border_radius=8)
        pygame.draw.rect(self.pantalla, COLOR_TENUE, BOTON_VOLVER_CENTRO, 2, border_radius=8)
        self.texto_centrado("VOLVER", BOTON_VOLVER_CENTRO.center, self.f_normal)

        for i in range(1, NOCHES_TOTALES + 1):
            fila = (i - 1) // 4
            col = (i - 1) % 4
            rect = pygame.Rect(ANCHO // 2 - 230 + col * 120, ALTO // 2 - 60 + fila * 80, 100, 60)
            color = (70, 90, 130) if i == self.noche_seleccionada else COLOR_PANEL
            pygame.draw.rect(self.pantalla, color, rect, border_radius=8)
            pygame.draw.rect(self.pantalla, COLOR_BARRA, rect, 2, border_radius=8)
            texto_n = f"Noche {i}" if i <= 7 else "Noche 8"
            self.texto_centrado(texto_n, rect.center, self.f_chico)

        self.texto_centrado("La Noche 8 se desbloquea al superar las 7 noches anteriores", (ANCHO // 2, ALTO // 2 + 130), self.f_chico, COLOR_TENUE)

    def dibujar_extras(self):
        self.pantalla.fill((12, 10, 14))
        self.texto_centrado("MENU DE EXTRAS - MODELOS Y JUMPSCARES", (ANCHO // 2, 70), self.f_titulo)

        titulo_extra, img_extra = self.lista_extras[self.extras_indice]
        self.texto_centrado(titulo_extra, (ANCHO // 2, 130), self.f_normal, COLOR_OK)

        # Mostrar imagen del extra si existe
        if img_extra:
            # Escalar proporcionalmente si es necesario
            rect_img = img_extra.get_rect(center=(ANCHO // 2, ALTO // 2))
            self.pantalla.blit(img_extra, rect_img)
        else:
            self.texto_centrado("[ Imagen no disponible ]", (ANCHO // 2, ALTO // 2), self.f_normal, COLOR_ALERTA)

        # Botones de navegación de extras
        btn_ant = pygame.Rect(ANCHO // 2 - 280, ALTO // 2 - 25, 100, 50)
        btn_sig = pygame.Rect(ANCHO // 2 + 180, ALTO // 2 - 25, 100, 50)
        btn_vol = pygame.Rect(ANCHO // 2 - 150, ALTO - 90, 300, 48)

        pygame.draw.rect(self.pantalla, COLOR_PANEL, btn_ant, border_radius=8)
        pygame.draw.rect(self.pantalla, COLOR_TENUE, btn_ant, 2, border_radius=8)
        self.texto_centrado("< ANTERIOR", btn_ant.center, self.f_chico)

        pygame.draw.rect(self.pantalla, COLOR_PANEL, btn_sig, border_radius=8)
        pygame.draw.rect(self.pantalla, COLOR_TENUE, btn_sig, 2, border_radius=8)
        self.texto_centrado("SIGUIENTE >", btn_sig.center, self.f_chico)

        pygame.draw.rect(self.pantalla, (35, 30, 45), btn_vol, border_radius=8)
        pygame.draw.rect(self.pantalla, COLOR_TENUE, btn_vol, 2, border_radius=8)
        self.texto_centrado("VOLVER AL MENU", btn_vol.center, self.f_normal)

    def dibujar_game_over(self):
        img = self.img_game_over_nm if (self.es_modo_boss and self.img_game_over_nm) else self.img_game_over
        if img:
            self.pantalla.blit(img, (0, 0))
        else:
            self.pantalla.fill((35, 8, 8))
            self.texto_centrado("GAME OVER", (ANCHO // 2, ALTO // 2 - 90), self.f_titulo, COLOR_ALERTA)

        self.texto_centrado(self.motivo_muerte, (ANCHO // 2, ALTO // 2), self.f_normal)
        self.texto_centrado("R para reintentar   |   M para volver al menu", (ANCHO // 2, ALTO // 2 + 80), self.f_normal, COLOR_TENUE)

    def dibujar_victoria(self):
        if self.img_victoria:
            self.pantalla.blit(self.img_victoria, (0, 0))
        else:
            self.pantalla.fill((10, 45, 20))
            self.texto_centrado("VICTORIA TOTAL", (ANCHO // 2, ALTO // 2 - 90), self.f_titulo, COLOR_OK)

        self.texto_centrado("Completaste las 8 Noches y derrotaste a Nightmare", (ANCHO // 2, ALTO // 2), self.f_normal)
        self.texto_centrado("M o ESC para volver al menu", (ANCHO // 2, ALTO // 2 + 80), self.f_normal, COLOR_TENUE)

    def dibujar_fin_noche(self):
        self.pantalla.fill((10, 40, 20))
        self.texto_centrado(f"NOCHE {self.noche_actual - 1} SUPERADA", (ANCHO // 2, ALTO // 2 - 70), self.f_titulo, COLOR_OK)
        self.texto_centrado("6:00 AM - Amanecio. Preparate para la siguiente.", (ANCHO // 2, ALTO // 2), self.f_normal)
        self.texto_centrado("R para continuar", (ANCHO // 2, ALTO // 2 + 50), self.f_normal, COLOR_TENUE)

    def dibujar_reloj(self):
        lbl = f"Noche {self.noche_actual} de {NOCHES_TOTALES}   |   {self.hora_actual()}:00 AM"
        if self.es_noche_8:
            lbl += "   [NIGHTMARE EXTREMO]"
        elif self.es_modo_boss:
            lbl += "   [BOSS]"
        self.texto_esquina(lbl, self.f_normal, 25, 20)

        progreso = self.tiempo_noche / SEGUNDOS_POR_NOCHE
        pygame.draw.rect(self.pantalla, COLOR_BARRA, (25, 58, 320, 7))
        pygame.draw.rect(self.pantalla, COLOR_OK, (25, 58, int(320 * progreso), 7))

    def dibujar_boton_volver(self):
        pygame.draw.rect(self.pantalla, (35, 30, 45), BOTON_VOLVER_CENTRO, border_radius=8)
        pygame.draw.rect(self.pantalla, COLOR_TENUE, BOTON_VOLVER_CENTRO, 2, border_radius=8)
        self.texto_centrado("VOLVER AL CENTRO", BOTON_VOLVER_CENTRO.center, self.f_normal)

    def dibujar_habitacion(self):
        area = pygame.Rect(40, 80, ANCHO - 80, BARRA_Y - 100)
        cx, cy = area.center

        if self.img_fondo:
            self.pantalla.blit(self.img_fondo, (0, 0))
        else:
            pygame.draw.rect(self.pantalla, COLOR_PANEL, area)
            pygame.draw.rect(self.pantalla, COLOR_BARRA, area, 2)

        if self.vista == "CENTER":
            self.texto_centrado("HABITACION - CENTRO", (cx, cy - 80), self.f_titulo)

            if self.img_pi: self.pantalla.blit(self.img_pi, (40, 80))
            if self.img_pd: self.pantalla.blit(self.img_pd, (ANCHO - 260, 80))

            img_arm = self.sprite_fase(self.imgs_armario, self.imgs_armario_nm, self.amenaza_armario)
            if img_arm: self.pantalla.blit(img_arm, (ANCHO // 2 - 140, 120))

            img_cama = self.sprite_fase(self.imgs_cama, self.imgs_cama_nm, self.amenaza_cama)
            if img_cama: self.pantalla.blit(img_cama, (ANCHO // 2 - 210, 430))

            self.texto_centrado("Haz clic en Puertas, Armario o Cama para ingresar", (cx, BARRA_Y - 20), self.f_chico, COLOR_TENUE)

        elif self.vista in ("LEFT_DOOR", "RIGHT_DOOR"):
            lado = self.vista
            img_cerrada = self.img_pi_cerrada if lado == "LEFT_DOOR" else self.img_pd_cerrada
            img_base = self.img_pi if lado == "LEFT_DOOR" else self.img_pd

            if self.puerta_cerrada:
                if img_cerrada:
                    self.pantalla.blit(img_cerrada, (cx - 110, cy - 250))
                else:
                    pygame.draw.rect(self.pantalla, COLOR_PUERTA_CERRADA, (cx - 150, area.top + 30, 300, area.height - 120))
            else:
                img = None
                if self.yendose_timer[lado] > 0:
                    img = self.sprite_puerta_yendose(lado)
                    if img is None: img = img_base
                elif self.enemigos[lado]["en_puerta"]:
                    img = self.sprite_puerta_enemigo(lado)
                    if img is None: img = img_base
                else:
                    img = img_base

                if img:
                    self.pantalla.blit(img, (cx - 110, cy - 250))
                else:
                    pygame.draw.rect(self.pantalla, (45, 40, 50), (cx - 150, area.top + 30, 300, area.height - 120), 2)

            if self.linterna and not self.puerta_cerrada:
                self.linterna_transparente((cx, cy), 110)

            estado = "PUERTA CERRADA" if self.puerta_cerrada else "PUERTA ABIERTA"
            self.texto_centrado(estado, (cx, area.top + 50), self.f_normal, COLOR_TENUE)
            self.dibujar_boton_volver()

        elif self.vista == "CLOSET":
            img_arm = self.sprite_fase(self.imgs_armario, self.imgs_armario_nm, self.amenaza_armario)
            if img_arm:
                self.pantalla.blit(img_arm, (cx - 140, cy - 180))
            else:
                pygame.draw.rect(self.pantalla, (70, 60, 50), (cx - 140, area.top + 30, 280, area.height - 120))

            if self.linterna:
                self.linterna_transparente((cx, cy), 90)
            if self.puerta_cerrada:
                pygame.draw.line(self.pantalla, (25, 20, 15), (cx, area.top + 30), (cx, area.bottom - 100), 6)

            estado = "ARMARIO CERRADO" if self.puerta_cerrada else "ARMARIO ABIERTO"
            self.texto_centrado(estado, (cx, area.top + 50), self.f_normal, COLOR_TENUE)
            self.dibujar_boton_volver()

        elif self.vista == "BED":
            img_cama = self.sprite_fase(self.imgs_cama, self.imgs_cama_nm, self.amenaza_cama)
            if img_cama:
                self.pantalla.blit(img_cama, (cx - 210, cy - 110))
            else:
                pygame.draw.rect(self.pantalla, (55, 45, 65), (cx - 210, cy - 100, 420, 200))

            if self.linterna:
                self.linterna_transparente((cx, cy - 20), 90)

            self.texto_centrado("CAMA - mirando hacia atras", (cx, area.top + 50), self.f_normal, COLOR_TENUE)
            self.dibujar_boton_volver()

    def barra_amenaza(self, etiqueta, valor, y):
        x = ANCHO - 260
        t = self.f_chico.render(etiqueta, True, COLOR_TENUE)
        self.pantalla.blit(t, (x, y))
        pygame.draw.rect(self.pantalla, COLOR_BARRA, (x + 90, y + 3, 140, 14))
        color = COLOR_OK if valor < 60 else COLOR_ALERTA
        pygame.draw.rect(self.pantalla, color, (x + 90, y + 3, int(140 * valor / 100), 14))

    def dibujar_alertas(self):
        # Si las alertas / cheats están desactivadas, no se muestran las barras ni los avisos en pantalla
        if not self.alertas_activas:
            return

        en_puerta = self.vista in self.enemigos and self.enemigos[self.vista]["en_puerta"]
        if en_puerta:
            pulso = int(abs((pygame.time.get_ticks() % 800) - 400) / 400 * 120 + 135)
            pygame.draw.rect(self.pantalla, (pulso, 15, 15), self.pantalla.get_rect(), 8)
            self.texto_centrado("RESPIRACION", (ANCHO // 2, 118), self.f_normal, COLOR_ALERTA)

        if en_puerta and not self.puerta_cerrada:
            limite = 1.0 if self.es_noche_8 else (1.8 if self.noche_actual >= 7 else TIEMPO_MAX_PUERTA_ABIERTA)
            restante = limite - self.tiempo_puerta_abierta[self.vista]
            if restante > 0:
                self.texto_centrado(f"CIERRA LA PUERTA: {restante:.1f}s", (ANCHO // 2, 150), self.f_normal, COLOR_ALERTA)

        self.barra_amenaza("ARMARIO", self.amenaza_armario, 110)
        self.barra_amenaza("CAMA", self.amenaza_cama, 140)

    def dibujar_barra(self):
        pygame.draw.rect(self.pantalla, (12, 10, 14), (0, BARRA_Y, ANCHO, ALTO - BARRA_Y))
        for nombre, rect in BOTONES_NAVEGACION.items():
            color = (70, 90, 130) if self.vista == nombre else COLOR_PANEL
            pygame.draw.rect(self.pantalla, color, rect, border_radius=6)
            self.texto_centrado(ETIQUETAS[nombre], rect.center, self.f_chico)

    def dibujar(self):
        self.pantalla.fill(COLOR_FONDO)

        if self.estado == "MENU":
            self.dibujar_menu()
            return
        if self.estado == "MENU_NOCHES":
            self.dibujar_menu_noches()
            return
        if self.estado == "EXTRAS":
            self.dibujar_extras()
            return
        if self.estado == "JUMPSCARE":
            if self.es_modo_boss and self.img_jumpscare_nm_static:
                self.pantalla.blit(self.img_jumpscare_nm_static, (0, 0))
            elif self.imgs_jumpscare and any(self.imgs_jumpscare):
                self.pantalla.blit(self.imgs_jumpscare[self.jumpscare_frame], (0, 0))
            else:
                self.pantalla.fill((80, 0, 0))
                self.texto_centrado("JUMPSCARE", (ANCHO // 2, ALTO // 2), self.f_titulo, COLOR_ALERTA)
            return
        if self.estado == "GAME_OVER":
            self.dibujar_game_over()
            return
        if self.estado == "VICTORIA_TOTAL":
            self.dibujar_victoria()
            return
        if self.estado == "NOCHE_SUPERADA":
            self.dibujar_fin_noche()
            return

        self.dibujar_habitacion()
        self.dibujar_reloj()
        self.dibujar_alertas()
        self.dibujar_barra()

    def ejecutar(self):
        while True:
            dt = self.reloj.tick(FPS) / 1000.0
            dt = min(dt, 0.1)
            self.leer_entrada()
            self.actualizar(dt)
            self.dibujar()
            pygame.display.flip()

    def salir(self):
        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    Game().ejecutar()