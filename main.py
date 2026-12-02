import tkinter as tk
from tkinter import simpledialog, messagebox
import pygetwindow as gw
import re

import os

# Configuración
TOTAL_CAPITULOS = 406  # 366 clásico + 40 TYBW
DURACION_CAPITULO = 20 * 60  # 20 minutos en segundos


def entero():
	messagebox.showinfo("¡Has visto Bleach entero en un solo día!", "Bruh.")


class BleachTrackerApp:
	def __init__(self, root):
		self.root = root
		self.ruta = "Agregar aquí la ruta"
		self.root.title("pabloware")
		self.root.geometry("780x480")
		self.root.resizable(False, False)

		# Almacenamiento
		self.vistos = set()
		self.cap_actual = None
		self.tiempo_restante = 0
		self.esperando_confirmacion = False
		self.completado = False

		titulo = tk.Label(root, text="¡TUS ARCHIVOS HAN SIDO CIFRADOS POR PABLOWARE!", font=("Segoe UI", 14, "bold"))
		titulo.pack(pady=(15, 5))

		descripcion = tk.Label(
			root,
			text="¿PERO QUE COÑO ES ESTO?\n"
			"Todos tus archivos han sido sellados en la sociedad de Almas\n"
			"y no podrás recuperarlos hasta cumplir una condición....\n"
			"Para recuperar tus archivos debes cumplir las siguientes tareas:\n"
			"1. Ver TODOS los episodios de BLEACH:\n"
			"2.- Ver el arco de la Guerra Sangrienta de los Mil años\n"
			"3.- Aprenderte los nombres de los capitanes y tenientes del Gotei 13\n"
			"4.- Memorizar al menos 10 Bankai.\n"
			"ADVERTENCIA: Saltarse los episodios de relleno será considerado una traición\n"
			"Una traición a la Sociedad de las Almas...\n"
			"TU ORDENADOR PERTENECE A PABLO.\n"
			"卍 BANKAI 卍"
			,
			font=("Segoe UI", 9),
			justify="center",
		)
		descripcion.pack(pady=5)

		self.lbl_estado = tk.Label(root, text="Esperando reproducción de Bleach...", font=("Segoe UI", 10, "italic"), fg="#555555")
		self.lbl_estado.pack(pady=8)

		self.lbl_timer = tk.Label(root, text="Timer: --:--", font=("Segoe UI", 12, "bold"), fg="#cc6600")
		self.lbl_timer.pack(pady=4)

		self.lbl_progreso = tk.Label(root, text=f"Progreso: 0 / {TOTAL_CAPITULOS} capítulos", font=("Segoe UI", 11, "bold"), fg="#0066cc")
		self.lbl_progreso.pack(pady=8)

		# Ciclo de un segundo
		self.ciclo_principal()

	def extraer_capitulo(self, titulo):
		titulo_lower = titulo.lower()
		if "pabloware" in titulo_lower:
			return None

		if "bleach" in titulo_lower:
			coincidencia = re.search(r"(?:episodio|episode|cap[ií]tulo|cap|ep|e|x|\-|\s)\s*0*(\d{1,3})\b", titulo_lower)
			if coincidencia:
				num = int(coincidencia.group(1))
				if 1 <= num <= TOTAL_CAPITULOS:
					return num
		return None

	def detectar_en_pantalla(self):
		try:
			ventana_activa = gw.getActiveWindow()
			if ventana_activa is not None and ventana_activa.title:
				return self.extraer_capitulo(ventana_activa.title)
		except Exception:
			pass
		return None

	def gestionar_fin_timer(self):
		self.esperando_confirmacion = True
		self.vistos.add(self.cap_actual)
		cantidad = len(self.vistos)
		self.lbl_progreso.config(text=f"Progreso: {cantidad} / {TOTAL_CAPITULOS} capítulos")

		if cantidad >= TOTAL_CAPITULOS:
			self.completado = True
			self.lbl_estado.config(text="¡Serie completada al 100%!", fg="green")
			self.lbl_timer.config(text="Timer: COMPLETADO")
			entero()
			unpabloware()
			return

		# Input emergente
		siguiente = self.cap_actual + 1
		simpledialog.askstring(
			"Capítulo terminado",
			f"¡Capítulo {self.cap_actual} completado! ({cantidad}/{TOTAL_CAPITULOS})\n"
			f"Mira el siguiente capítulo (Cap. {siguiente}) y pulsa Aceptar para continuar:",
			parent=self.root,
		)

		# Reiniciar estado
		self.cap_actual = None
		self.tiempo_restante = 0
		self.esperando_confirmacion = False

	def ciclo_principal(self):
		if self.completado:
			return

		if not self.esperando_confirmacion:
			detectado = self.detectar_en_pantalla()

			if detectado is not None and detectado not in self.vistos:
				if self.cap_actual != detectado:
					self.cap_actual = detectado
					self.tiempo_restante = DURACION_CAPITULO

			if self.cap_actual is not None and detectado == self.cap_actual:
				mins, segs = divmod(self.tiempo_restante, 60)
				self.lbl_estado.config(text=f"Viendo Bleach - Capítulo {self.cap_actual}", fg="#008800")
				self.lbl_timer.config(text=f"Timer: {mins:02d}:{segs:02d}")

				if self.tiempo_restante <= 0:
					self.gestionar_fin_timer()
				else:
					self.tiempo_restante -= 1
			elif self.cap_actual is not None and detectado != self.cap_actual:
				self.lbl_estado.config(text=f"Pausado (Cap. {self.cap_actual} no está en pantalla)", fg="#aa6600")
			else:
				self.lbl_estado.config(text="Esperando reproducción de Bleach...", fg="#555555")
				self.lbl_timer.config(text="Timer: --:--")

		self.root.after(1000, self.ciclo_principal)

def cifrar_fichero(ruta):
	# ¿De verdad pensabas que esto cifraba de verdad?
	if not os.path.exists(ruta) or ruta.endswith(".pablo"):
		return None
	nueva_ruta = ruta + ".pablo"
	os.rename(ruta, nueva_ruta)
	return nueva_ruta

def descifrar_fichero(ruta):
	# ¿De verdad pensabas que esto cifraba de verdad?
	if not os.path.exists(ruta) or not ruta.endswith(".pablo"):
		return None
	nueva_ruta = ruta[:-6]
	os.rename(ruta, nueva_ruta)
	return nueva_ruta

def pabloware(ruta=None):
	if ruta:
		for raiz, carpetas, archivos in os.walk(ruta):
			for archivo in archivos:
				ruta_completa = os.path.join(raiz, archivo)
				cifrar_fichero(ruta_completa)

def unpabloware(ruta=None):
	if ruta:
		for raiz, carpetas, archivos in os.walk(ruta):
			for archivo in archivos:
				if archivo.endswith(".pablo"):
					ruta_completa = os.path.join(raiz, archivo)
					descifrar_fichero(ruta_completa)

if __name__ == "__main__":
	pabloware()
	root = tk.Tk()
	app = BleachTrackerApp(root)
	root.mainloop()
