import tkinter as tk
import customtkinter as ctk
import os
import webbrowser

# Configuración de alta gama
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class ExclusiveAdmin(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Ventana Principal
        self.title("ExclusiveSession | Control Center V.I.P")
        self.geometry("1000x650")
        
        # Protocolo para cerrar la ventana correctamente
        self.protocol("WM_DELETE_WINDOW", self.quit_app)

        # Configuración de Grid (Layout)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # --- BARRA LATERAL (SIDEBAR) ---
        self.sidebar = ctk.CTkFrame(self, width=200, corner_radius=0, fg_color="#1a1a1a")
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        
        self.logo_label = ctk.CTkLabel(self.sidebar, text="EXCLUSIVE\nSESSION", font=ctk.CTkFont(family="Impact", size=25, weight="bold"), text_color="#d4af37")
        self.logo_label.pack(pady=30)

        self.btn_dashboard = ctk.CTkButton(self.sidebar, text="Escritorio", fg_color="transparent", anchor="w")
        self.btn_dashboard.pack(fill="x", padx=20, pady=10)

        self.btn_editor = ctk.CTkButton(self.sidebar, text="Editar Textos Web", fg_color="transparent", anchor="w", command=self.mostrar_editor)
        self.btn_editor.pack(fill="x", padx=20, pady=10)

        self.btn_media = ctk.CTkButton(self.sidebar, text="Galería y Videos", fg_color="transparent", anchor="w")
        self.btn_media.pack(fill="x", padx=20, pady=10)

        self.btn_view = ctk.CTkButton(self.sidebar, text="Ver mi Web", fg_color="#333", command=lambda: webbrowser.open("https://exclusive-session.github.io"))
        self.btn_view.pack(side="bottom", fill="x", padx=20, pady=20)

        # --- CONTENIDO PRINCIPAL ---
        self.main_frame = ctk.CTkFrame(self, fg_color="#0f0f0f", corner_radius=15)
        self.main_frame.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")

        # Título de Sección
        self.section_title = ctk.CTkLabel(self.main_frame, text="Editor de Contenido Web", font=ctk.CTkFont(size=22, weight="bold"))
        self.section_title.pack(pady=(20, 10), padx=30, anchor="w")

        # Editor de Texto (Aquí verás el contenido de tu web)
        self.text_editor = ctk.CTkTextbox(self.main_frame, width=700, height=350, font=("Consolas", 12))
        self.text_editor.pack(pady=10, padx=30, fill="both", expand=True)
        
        # Botones de Acción Inferiores
        self.action_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.action_frame.pack(fill="x", side="bottom", pady=20, padx=30)

        self.btn_save = ctk.CTkButton(self.action_frame, text="Guardar Cambios Locales", fg_color="#d4af37", text_color="black", font=ctk.CTkFont(weight="bold"), command=self.guardar_html)
        self.btn_save.pack(side="left", padx=5)

        self.btn_deploy = ctk.CTkButton(self.action_frame, text="🚀 PUBLICAR EN INTERNET", fg_color="#2ea44f", hover_color="#238636", font=ctk.CTkFont(weight="bold"), command=self.publicar)
        self.btn_deploy.pack(side="right", padx=5)

        self.cargar_contenido_inicial()

    def cargar_contenido_inicial(self):
        if os.path.exists("index.html"):
            with open("index.html", "r", encoding="utf-8") as f:
                content = f.read()
                self.text_editor.insert("1.0", content)

    def mostrar_editor(self):
        # Aquí podrías cargar diferentes archivos o secciones
        pass

    def guardar_html(self):
        nuevo_contenido = self.text_editor.get("1.0", "end-1c")
        with open("index.html", "w", encoding="utf-8") as f:
            f.write(nuevo_contenido)
        print("Cambios guardados localmente.")

    def publicar(self):
        self.guardar_html()
        os.system("cd ~/mi-web-libros && ./subir.sh")

    def quit_app(self):
        self.destroy()
        exit()

if __name__ == "__main__":
    app = ExclusiveAdmin()
    app.mainloop()
