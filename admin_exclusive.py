import customtkinter as ctk
import os, re, shutil, webbrowser

class ExclusiveAdmin(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Exclusive Session V.I.P. - Manager")
        self.geometry("1000x700")
        self.configure(fg_color="#0f111a")

        # Sidebar
        self.sidebar = ctk.CTkFrame(self, width=200, fg_color="#1a1c23").pack(side="left", fill="y")
        ctk.CTkButton(self, text="🌐 VER WEB", command=lambda: webbrowser.open("https://exclusive-session.github.io")).pack(pady=10)

        # Secciones
        ctk.CTkLabel(self, text="EDITOR DE CONTENIDO", font=("Arial", 25, "bold"), text_color="#d4af37").pack(pady=20)
        
        self.entry_promo = ctk.CTkEntry(self, placeholder_text="Texto de la Promo...", width=500)
        self.entry_promo.pack(pady=10)

        self.btn_fotos = ctk.CTkButton(self, text="📷 SELECCIONAR FOTOS PARA GALERÍA", fg_color="#8e44ad", command=self.seleccionar_fotos)
        self.btn_fotos.pack(pady=10)

        self.btn_publish = ctk.CTkButton(self, text="🚀 PUBLICAR TODO EN LA WEB", fg_color="#e74c3c", height=50, command=self.publicar)
        self.btn_publish.pack(pady=40)
        
        self.status = ctk.CTkLabel(self, text="Sistema Online", text_color="green")
        self.status.pack()

    def seleccionar_fotos(self):
        files = ctk.filedialog.askopenfilenames(title="Selecciona trabajos")
        if files:
            dest = os.path.expanduser("~/mi-web-libros/fotos/")
            os.makedirs(dest, exist_ok=True)
            for f in files:
                shutil.copy(f, dest)
            self.status.configure(text=f"✅ {len(files)} fotos listas para subir", text_color="cyan")

    def publicar(self):
        self.status.configure(text="Sincronizando con el servidor...", text_color="yellow")
        self.update()
        
        # Actualizar Promo en HTML
        promo = self.entry_promo.get()
        if promo:
            path = os.path.expanduser("~/mi-web-libros/index.html")
            with open(path, "r") as f: content = f.read()
            content = re.sub(r'<span id="promo_texto">.*?</span>', f'<span id="promo_texto">{promo}</span>', content)
            with open(path, "w") as f: f.write(content)

        # Git Push
        os.system("cd ~/mi-web-libros/ && git add . && git commit -m 'Update Gallery' && git push origin main")
        self.status.configure(text="🚀 ¡WEB ACTUALIZADA CON FOTOS!", text_color="green")

if __name__ == "__main__":
    app = ExclusiveAdmin()
    app.mainloop()
