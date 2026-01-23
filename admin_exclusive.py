import customtkinter as ctk
import os, re, shutil, webbrowser

ctk.set_appearance_mode("Dark")

class ExclusiveManager(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("EXCLUSIVE MANAGER V.I.P.")
        self.geometry("1100x750")
        self.configure(fg_color="#0f0f0f")

        # --- SIDEBAR ---
        self.sidebar = ctk.CTkFrame(self, width=220, corner_radius=0, fg_color="#001a33")
        self.sidebar.pack(side="left", fill="y")

        self.logo = ctk.CTkLabel(self.sidebar, text="EXCLUSIVE\nSESSION", font=("Georgia", 24, "bold"), text_color="#d4af37")
        self.logo.pack(pady=40)

        self.menu_btn("🌐 VIEW WEBSITE", self.ver_web)
        self.menu_btn("📊 DASHBOARD", None)
        self.menu_btn("✒️ ARTISTS", None)
        self.menu_btn("📷 GALLERY", self.subir_fotos)
        self.menu_btn("🛒 STORE", None)
        self.menu_btn("⚙️ SETTINGS", None)

        # --- MAIN PANEL ---
        self.main_frame = ctk.CTkScrollableFrame(self, fg_color="#1a1a1a", corner_radius=15)
        self.main_frame.pack(side="right", expand=True, fill="both", padx=20, pady=20)

        self.header = ctk.CTkLabel(self.main_frame, text="SISTEMA DE GESTIÓN ROBUSTO", font=("Arial", 28, "bold"), text_color="#ff9900")
        self.header.pack(pady=20)

        self.promo = self.create_input("📣 TEXTO DE PROMOCIÓN", "Ej: 50% en Piercings...")
        self.artistas = self.create_input("🎨 LISTA DE ARTISTAS", "Ej: Carlos Ruiz, Elena Ink...")
        self.tienda = self.create_input("🛒 PRODUCTOS TIENDA", "Ej: Crema Aftercare 5...")

        self.btn_subir = ctk.CTkButton(self.main_frame, text="🚀 SUBIR TRABAJOS A GALERÍA", fg_color="#1f4e78", height=50, font=("Arial", 16, "bold"), command=self.subir_fotos)
        self.btn_subir.pack(pady=10, fill="x", padx=100)

        self.btn_cloud = ctk.CTkButton(self.main_frame, text="🔥 PUBLISH TO CLOUD", fg_color="#d35400", height=60, font=("Arial", 20, "bold"), corner_radius=30, command=self.publicar)
        self.btn_cloud.pack(pady=30, fill="x", padx=80)

        self.status = ctk.CTkLabel(self.main_frame, text="SYSTEM READY", text_color="#2ecc71", font=("Arial", 14, "bold"))
        self.status.pack(pady=10)

    def menu_btn(self, text, command):
        btn = ctk.CTkButton(self.sidebar, text=text, fg_color="transparent", border_width=1, border_color="#1f4e78", anchor="w", height=45, hover_color="#1f4e78", command=command)
        btn.pack(pady=5, padx=15, fill="x")

    def create_input(self, label, placeholder):
        ctk.CTkLabel(self.main_frame, text=label, font=("Arial", 14, "bold"), text_color="#ffffff").pack(pady=(20,5))
        entry = ctk.CTkEntry(self.main_frame, placeholder_text=placeholder, width=600, height=40, fg_color="#2d2d2d", border_color="#444")
        entry.pack(pady=5)
        return entry

    def ver_web(self): webbrowser.open("https://exclusive-session.github.io")

    def subir_fotos(self):
        files = ctk.filedialog.askopenfilenames()
        if files:
            dest = os.path.expanduser("~/mi-web-libros/fotos/")
            os.makedirs(dest, exist_ok=True)
            for f in files: shutil.copy(f, dest)
            self.status.configure(text=f"✅ {len(files)} IMÁGENES LISTAS", text_color="#3498db")

    def publicar(self):
        self.status.configure(text="UPLOADING TO CLOUD...", text_color="#f1c40f")
        self.update()
        os.system("cd ~/mi-web-libros/ && git add . && git commit -m 'Professional UI Update' && git push origin main")
        self.status.configure(text="SYSTEM READY - SYNC COMPLETE", text_color="#2ecc71")

if __name__ == "__main__":
    app = ExclusiveManager()
    app.mainloop()
