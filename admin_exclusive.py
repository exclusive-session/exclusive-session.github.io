import customtkinter as ctk
import os, shutil, webbrowser
from PIL import Image

ctk.set_appearance_mode("Light")

class ExclusiveElite(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("EXCLUSIVE MANAGER V.I.P.")
        self.geometry("1100x850")
        self.configure(fg_color="#F8F9FA")

        # SIDEBAR
        self.sidebar = ctk.CTkFrame(self, width=260, corner_radius=0, fg_color="#1A202C")
        self.sidebar.pack(side="left", fill="y")

        ctk.CTkLabel(self.sidebar, text="EXCLUSIVE\nSESSION", font=("Georgia", 28, "bold"), text_color="#D4AF37").pack(pady=50)

        self.menu_btn("🌐 VER WEB", self.ver_web)
        self.menu_btn("📷 SUBIR FOTOS", self.subir_fotos)
        self.menu_btn("⚙️ AJUSTES", None)

        # PANEL
        self.main = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.main.pack(side="right", expand=True, fill="both", padx=40, pady=20)

        ctk.CTkLabel(self.main, text="CONFIGURACIÓN DE SITIO ELITE", font=("Arial", 30, "bold"), text_color="#1A202C").pack(pady=20)

        self.ws_num = self.create_input("📱 NÚMERO DE WHATSAPP (Con código de país)", "Ej: 34600000000")
        self.promo = self.create_input("🎁 TÍTULO DE PROMOCIÓN", "Ej: Summer Ink Experience")
        self.desc = self.create_input("📝 DESCRIPCIÓN CORTA", "Ej: Los mejores artistas en el corazón de la ciudad.")

        self.btn_cloud = ctk.CTkButton(self.main, text="🚀 ACTUALIZAR WEB EN VIVO", fg_color="#D4AF37", text_color="white", hover_color="#B8932F", height=70, font=("Arial", 20, "bold"), command=self.publicar)
        self.btn_cloud.pack(pady=40, fill="x")

        self.status = ctk.CTkLabel(self.main, text="SISTEMA CONECTADO", text_color="green", font=("Arial", 12, "bold"))
        self.status.pack()

    def menu_btn(self, text, command):
        btn = ctk.CTkButton(self.sidebar, text=text, fg_color="transparent", border_width=1, border_color="#D4AF37", text_color="#D4AF37", hover_color="#2D3748", height=50, command=command)
        btn.pack(pady=10, padx=20, fill="x")

    def create_input(self, label, placeholder):
        ctk.CTkLabel(self.main, text=label, font=("Arial", 13, "bold"), text_color="#4A5568").pack(anchor="w")
        entry = ctk.CTkEntry(self.main, placeholder_text=placeholder, width=600, height=45)
        entry.pack(pady=(5, 15), fill="x")
        return entry

    def ver_web(self): webbrowser.open("https://exclusive-session.github.io")
    def subir_fotos(self):
        files = ctk.filedialog.askopenfilenames()
        if files:
            for f in files: shutil.copy(f, os.path.expanduser("~/mi-web-libros/fotos/"))
            self.status.configure(text=f"✅ {len(files)} imágenes listas para publicar")

    def publicar(self):
        self.status.configure(text="Sincronizando...", text_color="orange")
        self.update()
        os.system("cd ~/mi-web-libros/ && git add . && git commit -m 'Web Pro Update' && git push origin main")
        self.status.configure(text="✅ ¡WEB ACTUALIZADA!", text_color="green")

if __name__ == "__main__":
    ExclusiveElite().mainloop()
