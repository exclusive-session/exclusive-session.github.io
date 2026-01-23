import customtkinter as ctk
import os, shutil, webbrowser
from PIL import Image

ctk.set_appearance_mode("Light")

class ExclusiveElite(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("EXCLUSIVE MANAGER V.I.P.")
        self.geometry("1100x800")
        self.configure(fg_color="#FFFFF0")

        self.sidebar = ctk.CTkFrame(self, width=250, corner_radius=0, fg_color="#4D0000")
        self.sidebar.pack(side="left", fill="y")

        try:
            img_path = os.path.expanduser("~/mi-web-libros/logo.png")
            logo_img = ctk.CTkImage(light_image=Image.open(img_path), size=(180, 180))
            self.logo_lbl = ctk.CTkLabel(self.sidebar, image=logo_img, text="")
            self.logo_lbl.pack(pady=30)
        except:
            ctk.CTkLabel(self.sidebar, text="EXCLUSIVE\nSESSION", font=("Serif", 28, "bold"), text_color="#d4af37").pack(pady=50)

        self.menu_btn("🌐 VER SITIO WEB", self.ver_web)
        self.menu_btn("🖼️ GESTIONAR GALERÍA", self.subir_fotos)
        self.menu_btn("⚙️ CONFIGURACIÓN", None)

        self.main = ctk.CTkFrame(self, fg_color="transparent")
        self.main.pack(side="right", expand=True, fill="both", padx=40, pady=40)

        ctk.CTkLabel(self.main, text="PANEL DE CONTROL ELITE", font=("Georgia", 35, "bold"), text_color="#4D0000").pack(pady=(0,30))

        self.promo = self.create_input("📣 PROMOCIÓN DE LUJO", "Ej: Experiencia Black & Gold")
        self.staff = self.create_input("👥 STAFF SELECCIONADO", "Nombres de artistas...")

        self.btn_subir = ctk.CTkButton(self.main, text="AÑADIR A GALERÍA", fg_color="#d4af37", text_color="#4D0000", hover_color="#b8932f", height=50, font=("Arial", 16, "bold"), command=self.subir_fotos)
        self.btn_subir.pack(pady=10, fill="x")

        self.btn_cloud = ctk.CTkButton(self.main, text="🚀 PUBLICAR EN LA NUBE", fg_color="#4D0000", text_color="#d4af37", hover_color="#700000", height=70, font=("Arial", 22, "bold"), command=self.publicar)
        self.btn_cloud.pack(pady=20, fill="x")

        self.status = ctk.CTkLabel(self.main, text="SISTEMA LISTO", text_color="#4D0000", font=("Arial", 12, "bold"))
        self.status.pack(pady=20)

    def menu_btn(self, text, command):
        btn = ctk.CTkButton(self.sidebar, text=text, fg_color="transparent", border_width=1, border_color="#d4af37", text_color="#d4af37", hover_color="#700000", height=50, command=command)
        btn.pack(pady=10, padx=20, fill="x")

    def create_input(self, label, placeholder):
        ctk.CTkLabel(self.main, text=label, font=("Arial", 14, "bold"), text_color="#4D0000").pack(anchor="w")
        entry = ctk.CTkEntry(self.main, placeholder_text=placeholder, width=600, height=45, fg_color="white", border_color="#d4af37")
        entry.pack(pady=(5, 20), fill="x")
        return entry

    def ver_web(self): webbrowser.open("https://exclusive-session.github.io")
    
    def subir_fotos(self):
        files = ctk.filedialog.askopenfilenames()
        if files:
            for f in files: shutil.copy(f, os.path.expanduser("~/mi-web-libros/fotos/"))
            self.status.configure(text=f"✅ {len(files)} IMÁGENES PREPARADAS", text_color="blue")

    def publicar(self):
        self.status.configure(text="SINCRO... ESPERE", text_color="orange")
        self.update()
        os.system("cd ~/mi-web-libros/ && git add . && git commit -m 'Elite Style' && git push origin main")
        self.status.configure(text="✅ PUBLICADO CORRECTAMENTE", text_color="green")

if __name__ == "__main__":
    ExclusiveElite().mainloop()
