import customtkinter as ctk
import os, re, shutil, webbrowser

ctk.set_appearance_mode("Light")

class ExclusiveAdmin(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Manager V.I.P. - Exclusive Session")
        self.geometry("1000x750")
        self.configure(fg_color="#f5f5dc") # Fondo Crema

        # --- SIDEBAR (Azul/Rojo Gradient Style) ---
        self.sidebar = ctk.CTkFrame(self, width=220, fg_color="#001f3f", corner_radius=0)
        self.sidebar.pack(side="left", fill="y")
        
        ctk.CTkLabel(self.sidebar, text="EXCLUSIVE\nSESSION", font=("Arial", 22, "bold"), text_color="#d4af37").pack(pady=30)
        ctk.CTkButton(self.sidebar, text="🌐 VER MI WEB", fg_color="#8b0000", hover_color="#ff0000", command=lambda: webbrowser.open("https://exclusive-session.github.io")).pack(pady=10, padx=20)

        # --- MAIN ---
        self.scroll = ctk.CTkScrollableFrame(self, fg_color="#f5f5dc")
        self.scroll.pack(side="right", expand=True, fill="both", padx=10, pady=10)

        ctk.CTkLabel(self.scroll, text="PANEL DE GESTIÓN V.I.P.", font=("Arial", 28, "bold"), text_color="#001f3f").pack(pady=10)

        # Secciones de edición
        self.crear_seccion("🔥 PROMO SEMANAL", "entry_promo", "Ej: 2x1 en Realismo...")
        self.crear_seccion("🎨 GESTIÓN DE ARTISTAS", "entry_artistas", "Nombres de artistas (separados por coma)...")
        self.crear_seccion("🛒 TIENDA / PRODUCTOS", "entry_tienda", "Nuevos productos en stock...")
        
        # Botones de Acción
        ctk.CTkButton(self.scroll, text="📷 SUBIR FOTOS A GALERÍA", fg_color="#001f3f", height=45, command=self.seleccionar_fotos).pack(pady=20, fill="x", padx=100)
        
        self.btn_pub = ctk.CTkButton(self.scroll, text="🚀 PUBLICAR TODO", fg_color="#8b0000", height=60, font=("Arial", 18, "bold"), command=self.publicar)
        self.btn_pub.pack(pady=10, fill="x", padx=100)
        
        self.status = ctk.CTkLabel(self.scroll, text="Conectado al servidor", text_color="green")
        self.status.pack()

    def crear_seccion(self, titulo, atributo, placeholder):
        ctk.CTkLabel(self.scroll, text=titulo, font=("Arial", 14, "bold"), text_color="#8b0000").pack(pady=(20,5))
        setattr(self, atributo, ctk.CTkEntry(self.scroll, placeholder_text=placeholder, width=600, height=40, fg_color="white", text_color="black"))
        getattr(self, atributo).pack()

    def seleccionar_fotos(self):
        files = ctk.filedialog.askopenfilenames()
        if files:
            dest = os.path.expanduser("~/mi-web-libros/fotos/")
            os.makedirs(dest, exist_ok=True)
            for f in files: shutil.copy(f, dest)
            self.status.configure(text=f"✅ {len(files)} fotos preparadas", text_color="blue")

    def publicar(self):
        self.status.configure(text="Sincronizando...", text_color="orange")
        self.update()
        # Lógica de guardado en HTML aquí (similar a la anterior)
        os.system("cd ~/mi-web-libros/ && git add . && git commit -m 'VIP Style Update' && git push origin main")
        self.status.configure(text="🚀 ¡WEB ACTUALIZADA!", text_color="green")

if __name__ == "__main__":
    app = ExclusiveAdmin()
    app.mainloop()
