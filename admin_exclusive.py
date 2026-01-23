import customtkinter as ctk
import os
import re
import webbrowser

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class ExclusiveAdmin(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Exclusive Session - Admin Control Center V.I.P.")
        self.geometry("1000x650")

        # Configuración de Grid
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # --- SIDEBAR ---
        self.sidebar = ctk.CTkFrame(self, width=200, corner_radius=0, fg_color="#1a1c23")
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        
        ctk.CTkLabel(self.sidebar, text="EXCLUSIVE\nSESSION", 
                    font=ctk.CTkFont(size=22, weight="bold"), text_color="#e74c3c").pack(pady=30)

        # Botón para abrir la web
        ctk.CTkButton(self.sidebar, text="🌐 VER MI WEB", fg_color="#3498db", 
                     command=lambda: webbrowser.open("https://exclusive-session.github.io")).pack(pady=10, padx=20)
        
        ctk.CTkLabel(self.sidebar, text="v.2.0 Stable", text_color="gray").pack(side="bottom", pady=10)

        # --- PANEL CENTRAL ---
        self.main = ctk.CTkFrame(self, fg_color="#0f111a", corner_radius=0)
        self.main.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)

        ctk.CTkLabel(self.main, text="PANEL DE CONTROL V.I.P.", font=("Arial", 24, "bold"), text_color="#d4af37").pack(pady=20)

        # Sección de Promoción
        self.box_promo = ctk.CTkFrame(self.main, fg_color="#1e222d", corner_radius=15)
        self.box_promo.pack(fill="x", padx=20, pady=10)
        ctk.CTkLabel(self.box_promo, text="🔥 EDITAR PROMO DE LA SEMANA", font=("Arial", 14, "bold")).pack(pady=10)
        self.entry_promo = ctk.CTkEntry(self.box_promo, placeholder_text="Ej: Tatuajes 2x1 este jueves...", width=500)
        self.entry_promo.pack(pady=10, padx=20)

        # Sección de Video
        self.box_video = ctk.CTkFrame(self.main, fg_color="#1e222d", corner_radius=15)
        self.box_video.pack(fill="x", padx=20, pady=10)
        ctk.CTkLabel(self.box_video, text="📺 CAMBIAR VIDEO DE TRABAJOS (YouTube ID)", font=("Arial", 14, "bold")).pack(pady=10)
        self.entry_vid = ctk.CTkEntry(self.box_video, placeholder_text="Ej: dQw4w9WgXcQ (Código después del v=)", width=500)
        self.entry_vid.pack(pady=10, padx=20)

        # Mensajes de Estado
        self.status = ctk.CTkLabel(self.main, text="Listo para editar", text_color="gray")
        self.status.pack(pady=10)

        # Botones de Acción
        self.btn_save = ctk.CTkButton(self.main, text="1. GUARDAR CAMBIOS LOCALES", 
                                     fg_color="#27ae60", height=45, font=("Arial", 13, "bold"), 
                                     command=self.aplicar_cambios)
        self.btn_save.pack(pady=5, fill="x", padx=100)

        self.btn_publish = ctk.CTkButton(self.main, text="2. 🚀 PUBLICAR EN INTERNET", 
                                        fg_color="#e74c3c", height=50, font=("Arial", 15, "bold"), 
                                        command=self.publicar)
        self.btn_publish.pack(pady=20, fill="x", padx=100)

    def aplicar_cambios(self):
        html_path = os.path.expanduser("~/mi-web-libros/index.html")
        try:
            with open(html_path, "r", encoding="utf-8") as f:
                content = f.read()

            # Reemplazo de Promo
            txt = self.entry_promo.get()
            if txt:
                content = re.sub(r'<span id="promo_texto">.*?</span>', f'<span id="promo_texto">{txt}</span>', content)

            # Reemplazo de Video
            vid = self.entry_vid.get()
            if vid:
                embed = f'<iframe width="100%" height="315" src="https://www.youtube.com/embed/{vid}" frameborder="0" allowfullscreen></iframe>'
                content = re.sub(r'<div id="video1">.*?</div>', f'<div id="video1">{embed}</div>', content)

            with open(html_path, "w", encoding="utf-8") as f:
                f.write(content)
            
            self.status.configure(text="✅ CAMBIOS GUARDADOS LOCALMENTE", text_color="#2ecc71")
        except Exception as e:
            self.status.configure(text=f"❌ Error: {e}", text_color="red")

    def publicar(self):
        self.status.configure(text="Subiendo a GitHub... por favor espera", text_color="yellow")
        self.update()
        token = os.getenv("GITHUB_TOKEN")
        cmd = f"cd ~/mi-web-libros/ && git add . && git commit -m 'Web Update VIP' && git push https://{token}@github.com/exclusive-session/exclusive-session.github.io.git main"
        
        if os.system(cmd) == 0:
            self.status.configure(text="🚀 ¡TODO EN VIVO! Revisa tu web en 1 minuto.", text_color="#3498db")
        else:
            self.status.configure(text="❌ Falló la subida. Revisa el Token.", text_color="red")

if __name__ == "__main__":
    app = ExclusiveAdmin()
    app.mainloop()
