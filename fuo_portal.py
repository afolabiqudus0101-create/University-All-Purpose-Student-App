# The window theme appearance
ctk.set_appearance_mode("Light")
ctk.set_default_color_theme("green")

class FUOPortalApp(ctk.CTK):
    def __init__(self):
        super().__init__()

        self.student_profile = {
            "name": "Qudus Gbolahan Afolabi",
            "matric": "FUO/24/0000",
            "programme": "B.sc Computer Science",
            "level": "200 Level",
            "cgpa": "4.00"
        }

        # Main Application Window
        self.title("Fountain University Student Portal")
        self.geometry("450x750")
        self.configure(fg_color="#F8F9FA") # Soft clean off-white background

        # ====================================
        # 1. TOP HEADER BANNER
        # ====================================
        self.header_frame = ctk.CTkFrame(self, fg_color="1E7E34", corner_radius=0, height=80)
        self.header_frame.pack(fill="x", side="top")
        self.header_frame.pack_propogate(False)

        self.welcome_label = ctk.CtlLabel(
            self.header_frame,
            text=f"Welcome, {self._student_profile['name']}",
            font=ctk.CTkFont(family="Arial", size=18, weight= "bold"),
            text_color="white" 
        )
        self.welcome_label.pack(pady=25, padx=20, anchor="w")

        #====================================
        # 2. PROFILE INFORMATION DISPLAY CARD
        #====================================
        self.profile_card = ctk.CTkFrame(self, fg_color="white", border_width=1, border_color="E0E0E0")
        self.profile_card.pack(fill="x", padx= 20, pady= 20)

        #Student Quick STatistics Details
        self.add_profile_row("Full name:", self.student_profile["name"], 0)
        self.add_profile_row("Matric Number:", self.student_profile["matric"])