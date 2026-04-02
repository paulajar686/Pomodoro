import tkinter as tk
from tkinter import messagebox
import time
import threading
import pygame  # Para reproducir sonidos
from PIL import Image, ImageTk  # Para manejar imágenes de fondo

class VentanaPrincipal:
    def __init__(self, root):
        self.root = root
        self.root.title("Pomodoro - Menú Principal")
        self.root.geometry("400x300")
        
        # Paleta de colores
        self.bg_color = "#EEC383"
        self.button_color = "#F4A261"
        self.text_color = "#2F4F4F"
        
        # Cargar imagen de fondo
        try:
            self.bg_image = Image.open("capybara_bg.png")
            self.bg_image = self.bg_image.resize((400, 300), Image.Resampling.LANCZOS)
            self.bg_photo = ImageTk.PhotoImage(self.bg_image)
            self.bg_label = tk.Label(root, image=self.bg_photo)
            self.bg_label.place(relwidth=1, relheight=1)
        except FileNotFoundError:
            self.bg_label = tk.Label(root, bg=self.bg_color)
            self.bg_label.place(relwidth=1, relheight=1)
        
        # Título
        tk.Label(root, text="Elige un modo:", font=("Arial", 20), bg=self.bg_color, fg=self.text_color).pack(pady=20)
        
        # Botones para cada modo
        tk.Button(root, text="Cronómetro", command=self.abrir_cronometro, bg=self.button_color, fg=self.text_color, font=("Arial", 14)).pack(pady=10)
        tk.Button(root, text="Cuenta atrás", command=self.abrir_countdown, bg=self.button_color, fg=self.text_color, font=("Arial", 14)).pack(pady=10)
        tk.Button(root, text="Alarma", command=self.abrir_alarma, bg=self.button_color, fg=self.text_color, font=("Arial", 14)).pack(pady=10)
    
    def abrir_cronometro(self):
        CronometroWindow()
    
    def abrir_countdown(self):
        CountdownWindow()
    
    def abrir_alarma(self):
        AlarmaWindow()

class CronometroWindow:
    def __init__(self):
        self.window = tk.Toplevel()
        self.window.title("Cronómetro")
        self.window.geometry("250x200")
        
        # Paleta y fondo
        bg_color = "#EEC383"
        button_color = "#F4A261"
        text_color = "#2F4F4F"
        
        try:
            bg_image = Image.open("capybara_bg.png")
            bg_image = bg_image.resize((400, 300), Image.Resampling.LANCZOS)
            bg_photo = ImageTk.PhotoImage(bg_image)
            bg_label = tk.Label(self.window, image=bg_photo)
            bg_label.place(relwidth=1, relheight=1)
            bg_label.image = bg_photo  # Mantener referencia
        except FileNotFoundError:
            bg_label = tk.Label(self.window, bg=bg_color)
            bg_label.place(relwidth=1, relheight=1)
        
        # Variables
        self.tiempo_inicio = 0
        self.tiempo_pausado = 0
        self.ejecutando = False
        
        # Etiqueta de tiempo
        self.etiqueta_tiempo = tk.Label(self.window, text="00:00:00", font=("Arial", 30), bg=bg_color, fg=text_color)
        self.etiqueta_tiempo.pack(pady=20)
        
        # Frame para centrar botones
        button_frame = tk.Frame(self.window, bg=bg_color)
        button_frame.pack(anchor="center", pady=20)
        
        # Botones centrados
        tk.Button(button_frame, text="Iniciar", command=self.iniciar, bg=button_color, fg=text_color).pack(side=tk.LEFT, padx=10)
        tk.Button(button_frame, text="Pausar", command=self.pausar, state=tk.DISABLED, bg=button_color, fg=text_color).pack(side=tk.LEFT, padx=10)
        tk.Button(button_frame, text="Reiniciar", command=self.reiniciar, bg=button_color, fg=text_color).pack(side=tk.LEFT, padx=10)
        
        self.actualizar_tiempo()
    
    def iniciar(self):
        if not self.ejecutando:
            self.tiempo_inicio = time.time() - self.tiempo_pausado
            self.ejecutando = True
    
    def pausar(self):
        if self.ejecutando:
            self.tiempo_pausado = time.time() - self.tiempo_inicio
            self.ejecutando = False
    
    def reiniciar(self):
        self.tiempo_inicio = 0
        self.tiempo_pausado = 0
        self.ejecutando = False
        self.etiqueta_tiempo.config(text="00:00:00")
    
    def actualizar_tiempo(self):
        if self.ejecutando:
            tiempo_transcurrido = time.time() - self.tiempo_inicio
            horas = int(tiempo_transcurrido // 3600)
            minutos = int((tiempo_transcurrido % 3600) // 60)
            segundos = int(tiempo_transcurrido % 60)
            self.etiqueta_tiempo.config(text=f"{horas:02}:{minutos:02}:{segundos:02}")
        self.window.after(1000, self.actualizar_tiempo)

class CountdownWindow:
    def __init__(self):
        self.window = tk.Toplevel()
        self.window.title("Cuenta atrás")
        self.window.geometry("290x250")
        
        # Paleta y fondo
        bg_color = "#EEC383"
        button_color = "#F4A261"
        text_color = "#2F4F4F"
        
        try:
            bg_image = Image.open("capybara_bg.png")
            bg_image = bg_image.resize((400, 350), Image.Resampling.LANCZOS)
            bg_photo = ImageTk.PhotoImage(bg_image)
            bg_label = tk.Label(self.window, image=bg_photo)
            bg_label.place(relwidth=1, relheight=1)
            bg_label.image = bg_photo
        except FileNotFoundError:
            bg_label = tk.Label(self.window, bg=bg_color)
            bg_label.place(relwidth=1, relheight=1)
        
        # Variables
        self.countdown_total = 0
        self.tiempo_inicio = 0
        self.ejecutando = False
        
        # Campos de entrada
        tk.Label(self.window, text="Horas:", bg=bg_color, fg=text_color).grid(row=0, column=0, padx=10, pady=10)
        self.entry_horas = tk.Entry(self.window, width=5)
        self.entry_horas.grid(row=0, column=1)
        
        tk.Label(self.window, text="Minutos:", bg=bg_color, fg=text_color).grid(row=0, column=2)
        self.entry_minutos = tk.Entry(self.window, width=5)
        self.entry_minutos.grid(row=0, column=3)
        
        tk.Label(self.window, text="Segundos:", bg=bg_color, fg=text_color).grid(row=0, column=4)
        self.entry_segundos = tk.Entry(self.window, width=5)
        self.entry_segundos.grid(row=0, column=5)
        
        # Etiqueta de tiempo
        self.etiqueta_tiempo = tk.Label(self.window, text="00:00:00", font=("Arial", 30), bg=bg_color, fg=text_color)
        self.etiqueta_tiempo.grid(row=1, column=0, columnspan=6, pady=20)
        
        # Frame para centrar botones
        button_frame = tk.Frame(self.window, bg=bg_color)
        button_frame.grid(row=2, column=0, columnspan=6, pady=20)
        
        # Botones centrados
        tk.Button(button_frame, text="Iniciar", command=self.iniciar, bg=button_color, fg=text_color).pack(side=tk.LEFT, padx=10)
        tk.Button(button_frame, text="Pausar", command=self.pausar, state=tk.DISABLED, bg=button_color, fg=text_color).pack(side=tk.LEFT, padx=10)
        tk.Button(button_frame, text="Reiniciar", command=self.reiniciar, bg=button_color, fg=text_color).pack(side=tk.LEFT, padx=10)
        
    def iniciar(self):
        try:
            horas = int(self.entry_horas.get() or 0)
            minutos = int(self.entry_minutos.get() or 0)
            segundos = int(self.entry_segundos.get() or 0)
            self.countdown_total = horas * 3600 + minutos * 60 + segundos
            if self.countdown_total <= 0:
                raise ValueError
            self.tiempo_inicio = time.time()
            self.ejecutando = True
        except ValueError:
            messagebox.showerror("Error", "Ingresa valores válidos.")
    
    def pausar(self):
        if self.ejecutando:
            self.countdown_total -= time.time() - self.tiempo_inicio
            self.ejecutando = False
    
    def reiniciar(self):
        self.countdown_total = 0
        self.tiempo_inicio = 0
        self.ejecutando = False
        self.etiqueta_tiempo.config(text="00:00:00")
    
    def actualizar_tiempo(self):
        if self.ejecutando:
            tiempo_restante = self.countdown_total - (time.time() - self.tiempo_inicio)
            if tiempo_restante <= 0:
                self.reproducir_sonido()
                messagebox.showinfo("¡Tiempo terminado!", "Cuenta atrás completada.")
                self.reiniciar()
                return
            horas = int(tiempo_restante // 3600)
            minutos = int((tiempo_restante % 3600) // 60)
            segundos = int(tiempo_restante % 60)
            self.etiqueta_tiempo.config(text=f"{horas:02}:{minutos:02}:{segundos:02}")
        self.window.after(1000, self.actualizar_tiempo)
    
    def reproducir_sonido(self):
        try:
            pygame.mixer.music.load("capybara_sound.wav")
            pygame.mixer.music.play()
        except:
            import winsound
            winsound.Beep(1000, 1000)

class AlarmaWindow:
    def __init__(self):
        self.window = tk.Toplevel()
        self.window.title("Alarma")
        self.window.geometry("250x250")
        
        # Paleta y fondo
        bg_color = "#EEC383"
        button_color = "#F4A261"
        text_color = "#2F4F4F"
        
        try:
            bg_image = Image.open("capybara_bg.png")
            bg_image = bg_image.resize((400, 300), Image.Resampling.LANCZOS)
            bg_photo = ImageTk.PhotoImage(bg_image)
            bg_label = tk.Label(self.window, image=bg_photo)
            bg_label.place(relwidth=1, relheight=1)
            bg_label.image = bg_photo
        except FileNotFoundError:
            bg_label = tk.Label(self.window, bg=bg_color)
            bg_label.place(relwidth=1, relheight=1)
        
        # Variables
        self.alarma_hora = None
        self.ejecutando = False
        
        # Campo de entrada
        tk.Label(self.window, text="Hora (HH:MM):", bg=bg_color, fg=text_color).pack(pady=10)
        self.entry_alarma = tk.Entry(self.window, width=10)
        self.entry_alarma.pack()
        
        # Etiqueta de tiempo actual
        self.etiqueta_tiempo = tk.Label(self.window, text="00:00:00", font=("Arial", 30), bg=bg_color, fg=text_color)
        self.etiqueta_tiempo.pack(pady=20)
        
        # Frame para centrar botones
        button_frame = tk.Frame(self.window, bg=bg_color)
        button_frame.pack(anchor="center", pady=20)
        
        # Botones centrados
        tk.Button(button_frame, text="Iniciar", command=self.iniciar, bg=button_color, fg=text_color).pack(side=tk.LEFT, padx=10)
        tk.Button(button_frame, text="Reiniciar", command=self.reiniciar, bg=button_color, fg=text_color).pack(side=tk.LEFT, padx=10)
        
        self.actualizar_tiempo()
    
    def iniciar(self):
        try:
            hora_str = self.entry_alarma.get()
            self.alarma_hora = time.strptime(hora_str, "%H:%M")
            self.ejecutando = True
            threading.Thread(target=self.verificar_alarma).start()
        except ValueError:
            messagebox.showerror("Error", "Ingresa una hora válida en formato HH:MM.")
    
    def reiniciar(self):
        self.alarma_hora = None
        self.ejecutando = False
    
    def actualizar_tiempo(self):
        ahora = time.localtime()
        self.etiqueta_tiempo.config(text=f"{ahora.tm_hour:02}:{ahora.tm_min:02}:{ahora.tm_sec:02}")
        self.window.after(1000, self.actualizar_tiempo)
    
    def verificar_alarma(self):
        while self.ejecutando:
            ahora = time.localtime()
            if ahora.tm_hour == self.alarma_hora.tm_hour and ahora.tm_min == self.alarma_hora.tm_min:
                self.reproducir_sonido()
                messagebox.showinfo("¡Alarma!", "Hora establecida alcanzada.")
                self.reiniciar()
                break
            time.sleep(1)
    
    def reproducir_sonido(self):
        try:
            pygame.mixer.music.load("capybara_sound.wav")
            pygame.mixer.music.play()
        except:
            import winsound
            winsound.Beep(1000, 1000)

# Crear la ventana principal
if __name__ == "__main__":
    root = tk.Tk()
    app = VentanaPrincipal(root)
    root.mainloop()
