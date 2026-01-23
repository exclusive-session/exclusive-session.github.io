import customtkinter as ctk
import os, re, shutil

class ExclusiveAdmin(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("EXCLUSIVE MANAGER V.I.P.")
        self.geometry("1000x800")
        self.configure(fg_color="#f5f5dc")

        # Layout robusto
        self.sidebar = ctk.CTkFrame(self, width=250, fg_color="#001f3f").pack(side="left", fill="y")
        self.main = ctk.CTkScrollableFrame(self, fg_color="#f5f5dc").pack(side="right", expand=True, fill="both", padx=20, pady=20)

        ctk.CTkLabel(self, text="SISTEMA DE GESTIÓN ROBUSTO", font=("Arial", 26, "bold"), text_color="#8b0000").pack(pady=20)

        # Campos de texto
        self.promo = self.add_input("📣 TEXTO DE PROMOCIÓN", "Ej: 50% en Piercings este viernes")
        self.artistas = self.add_input("🎨 LISTA DE ARTISTAS", "Ej: Carlos (Realismo), Ana (Old School)")
        self.tienda = self.add_input("🛒 PRODUCTOS TIENDA", "Ej: Crema hidratante 0, Camisetas 5")

        # Botones
        ctk.CTkButton(self, text="📷 SUBIR TRABAJOS A GALERÍA", fg_color="#001f3f", command=self.subir_fotos).pack(pady=10)
        ctk.CTkButton(self, text="🚀 PUBLICAR TODO A INTERNET", fg_color="#8b0000", height=60, font=("Arial", 18, "bold"), command=self.publicar).pack(pady=20)
        
        self.status = ctk.CTkLabel(self, text="Sistema Preparado", text_color="gray")
        self.status.pack()

    def add_input(self, label, placeholder):
        ctk.CTkLabel(self, text=label, text_color="#001f3f", font=("Arial", 12, "bold")).pack(pady=(15,0))
        entry = ctk.CTkEntry(self, width=500, placeholder_text=placeholder)
        entry.pack(pady=5)
        return entry

    def subir_fotos(self):
        files = ctk.filedialog.askopenfilenames()
        for f in files: shutil.copy(f, os.path.expanduser("~/mi-web-libros/fotos/"))
        self.status.configure(text=f"✅ {len(files)} fotos listas", text_color="blue")

    def publicar(self):
        self.status.configure(text="Sincronizando...", text_color="orange")
        self.update()
        
        path = os.path.expanduser("~/mi-web-libros/index.html")
        with open(path, "r", encoding="utf-8") as f: content = f.read()
        
        # Inyección de datos
        content = re.sub(r'<span id="promo_texto">.*?</span>', f'<span id="promo_texto">{self.promo.get()}</span>', content)
        
        with open(path, "w", encoding="utf-8") as f: f.write(content)
        
        os.system("cd ~/mi-web-libros/ && git add . && git commit -m 'Robust System Update' && git push origin main")
        self.status.configure(text="🚀 ¡SISTEMA ACTUALIZADO!", text_color="green")

if __name__ == "__main__":
    ExclusiveAdmin().mainloop()
