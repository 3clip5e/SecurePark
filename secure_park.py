import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import hashlib
import re
import datetime
import random
from db_config import create_connection, execute_query
import time

class SecureParkApp:
    def __init__(self, root):
        self.root = root
        self.root.title("SECURE PARK")
        self.root.geometry("1000x600")
        self.root.configure(bg="#f0f0f0")
        
        self.current_user = None
        self.current_user_type = None
        
        self.connection = create_connection()
        if not self.connection:
            messagebox.showerror("Erreur de connexion", "Impossible de se connecter à la base de données MySQL")
            self.root.destroy()
            return
        
        self.frames = {}
        self.create_frames()
        self.show_frame("welcome")
    
    def create_frames(self):
        self.frames["welcome"] = tk.Frame(self.root, bg="#f0f0f0")
        self.frames["login"] = tk.Frame(self.root, bg="#f0f0f0")
        self.frames["register"] = tk.Frame(self.root, bg="#f0f0f0")
        self.frames["main"] = tk.Frame(self.root, bg="#f0f0f0")
        # self.init_main_frame()  
        self.frames["main"].pack(fill=tk.BOTH, expand=True)
        self.frames["search_parking"] = tk.Frame(self.root, bg="#f0f0f0")
        self.frames["vehicles"] = tk.Frame(self.root, bg="#f0f0f0")
        self.frames["profile"] = tk.Frame(self.root, bg="#f0f0f0")
        self.frames["admin"] = tk.Frame(self.root, bg="#f0f0f0")
        self.frames["manage_parking"] = tk.Frame(self.root, bg="#f0f0f0")
        self.frames["manage_users"] = tk.Frame(self.root, bg="#f0f0f0")
        self.frames["reservation"] = tk.Frame(self.root, bg="#f0f0f0")
        self.frames["reservation_history"] = tk.Frame(self.root, bg="#f0f0f0")
        self.frames["payment"] = tk.Frame(self.root, bg="#f0f0f0")
        
        self.init_welcome_frame()
        self.init_login_frame()
        self.init_register_frame()
    
    def show_frame(self, frame_name):
        for frame in self.frames.values():
            frame.pack_forget()
            
        if frame_name == "main" and self.current_user:
            self.init_main_frame()  
        
        if frame_name == "search_parking":  
            self.init_search_parking_frame()
        
        if frame_name == "vehicles":  
            self.init_vehicles_frame()
            
        if frame_name == "profile":  
            self.init_profile_frame()
            
        if frame_name == "admin":  
            self.init_admin_frame()
            
        if frame_name == "reservation_history":  
            self.show_reservation_history()
            
        self.frames[frame_name].pack(fill=tk.BOTH, expand=True)
    
    def init_welcome_frame(self):
        frame = self.frames["welcome"]
        title_label = tk.Label(frame, text="SECURE PARK", font=("Arial", 24, "bold"), bg="#f0f0f0", fg="#333333")
        title_label.pack(pady=30)
        subtitle_label = tk.Label(frame, text="Système de gestion de parking intelligent", font=("Arial", 14), bg="#f0f0f0", fg="#555555")
        subtitle_label.pack(pady=10)
        
        button_frame = tk.Frame(frame, bg="#f0f0f0")
        button_frame.pack(pady=30)
        login_button = tk.Button(button_frame, text="Connexion", command=lambda: self.show_frame("login"))
        login_button.grid(row=0, column=0, padx=10)
        register_button = tk.Button(button_frame, text="Inscription", command=lambda: self.show_frame("register"))
        register_button.grid(row=0, column=1, padx=10)
        footer_label = tk.Label(frame, text="© 2025 SECURE PARK - Tous droits réservés", bg="#f0f0f0", fg="#888888")
        footer_label.pack(side=tk.BOTTOM, pady=10)
    
    def init_login_frame(self):
        frame = self.frames["login"]
        title_label = tk.Label(frame, text="Connexion", font=("Arial", 20, "bold"), bg="#f0f0f0", fg="#333333")
        title_label.pack(pady=30)
        
        form_frame = tk.Frame(frame, bg="#f0f0f0")
        form_frame.pack(pady=20)
        
        email_label = tk.Label(form_frame, text="Email:", bg="#f0f0f0")
        email_label.grid(row=0, column=0)
        self.login_email_var = tk.StringVar()
        email_entry = tk.Entry(form_frame, textvariable=self.login_email_var)
        email_entry.grid(row=0, column=1)
        
        password_label = tk.Label(form_frame, text="Mot de passe:", bg="#f0f0f0")
        password_label.grid(row=1, column=0)
        self.login_password_var = tk.StringVar()
        password_entry = tk.Entry(form_frame, textvariable=self.login_password_var, show="*")
        password_entry.grid(row=1, column=1)
        
        button_frame = tk.Frame(frame, bg="#f0f0f0")
        button_frame.pack(pady=20)
        login_button = tk.Button(button_frame, text="Se connecter", command=self.login)
        login_button.grid(row=0, column=0, padx=10)
        back_button = tk.Button(button_frame, text="Retour", command=lambda: self.show_frame("welcome"))
        back_button.grid(row=0, column=1, padx=10)
    
    def init_register_frame(self):
        frame = self.frames["register"]
        title_label = tk.Label(frame, text="Inscription", font=("Arial", 20, "bold"), bg="#f0f0f0", fg="#333333")
        title_label.pack(pady=40)

        form_frame = tk.Frame(frame, bg="#f0f0f0")
        form_frame.pack(pady=30)
        
        username_label = tk.Label(form_frame, text="Nom d'utilisateur:", bg="#f0f0f0", font=("Arial", 14))
        username_label.grid(row=0, column=0)
        self.register_username_var = tk.StringVar()
        username_entry = tk.Entry(form_frame, textvariable=self.register_username_var, font=("Arial", 14), width=30)
        username_entry.grid(row=0, column=1)
        
        email_label = tk.Label(form_frame, text="Email:", bg="#f0f0f0", font=("Arial", 14))
        email_label.grid(row=1, column=0)
        self.register_email_var = tk.StringVar()
        email_entry = tk.Entry(form_frame, textvariable=self.register_email_var, font=("Arial", 14), width=30)
        email_entry.grid(row=1, column=1)
        
        phone_label = tk.Label(form_frame, text="Téléphone:", bg="#f0f0f0", font=("Arial", 14))
        phone_label.grid(row=2, column=0)
        self.register_phone_var = tk.StringVar()
        phone_entry = tk.Entry(form_frame, textvariable=self.register_phone_var, font=("Arial", 14), width=30)
        phone_entry.grid(row=2, column=1)
        
        password_label = tk.Label(form_frame, text="Mot de passe:", bg="#f0f0f0", font=("Arial", 14))
        password_label.grid(row=3, column=0)
        self.register_password_var = tk.StringVar()
        password_entry = tk.Entry(form_frame, textvariable=self.register_password_var, show="*", font=("Arial", 14), width=30)
        password_entry.grid(row=3, column=1)
        
        confirm_password_label = tk.Label(form_frame, text="Confirmer mot de passe:", bg="#f0f0f0", font=("Arial", 14))
        confirm_password_label.grid(row=4, column=0)
        self.register_confirm_password_var = tk.StringVar()
        confirm_password_entry = tk.Entry(form_frame, textvariable=self.register_confirm_password_var, show="*", font=("Arial", 14), width=30)
        confirm_password_entry.grid(row=4, column=1)
        
        user_type_label = tk.Label(form_frame, text="Type d'utilisateur:", bg="#f0f0f0")
        user_type_label.grid(row=5, column=0)
        self.register_user_type_var = tk.StringVar(value="client")
        client_radio = tk.Radiobutton(form_frame, text="Client", variable=self.register_user_type_var, value="client", bg="#f0f0f0")
        client_radio.grid(row=5, column=1, sticky="w")
        manager_radio = tk.Radiobutton(form_frame, text="Gestionnaire", variable=self.register_user_type_var, value="manager", bg="#f0f0f0")
        manager_radio.grid(row=5, column=1, sticky="e")
        
        register_button = tk.Button(frame, text="S'inscrire", command=self.register)
        register_button.pack(pady=20)
        back_button = tk.Button(frame, text="Retour", command=lambda: self.show_frame("welcome"))
        back_button.pack(pady=20)
    
    def login(self):
        email = self.login_email_var.get()
        password = self.login_password_var.get()
        
        if not email or not password:
            messagebox.showerror("Erreur", "Veuillez remplir tous les champs")
            return
        
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        
        cursor = execute_query(self.connection, """
            SELECT id, username, email, user_type FROM users 
            WHERE email = %s AND password = %s
        """, (email, hashed_password))
        
        user = cursor.fetchone() if cursor else None
        
        if user:
            self.current_user = user
            self.current_user_type = user[3]
            messagebox.showinfo("Connexion réussie", f"Bienvenue, {user[1]} !")
            self.show_frame("main")
        else:
            messagebox.showerror("Erreur", "Email ou mot de passe incorrect")
    
    def register(self):
        username = self.register_username_var.get()
        email = self.register_email_var.get()
        phone = self.register_phone_var.get()
        password = self.register_password_var.get()
        confirm_password = self.register_confirm_password_var.get()
        user_type = self.register_user_type_var.get()
        
        if not all([username, email, phone, password, confirm_password]):
            messagebox.showerror("Erreur", "Veuillez remplir tous les champs")
            return
        
        if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            messagebox.showerror("Erreur", "Format d'email invalide")
            return
        
        if password != confirm_password:
            messagebox.showerror("Erreur", "Les mots de passe ne correspondent pas")
            return
        
        if len(password) < 8:
            messagebox.showerror("Erreur", "Le mot de passe doit contenir au moins 8 caractères")
            return
        
        cursor = execute_query(self.connection, "SELECT id FROM users WHERE email = %s", (email,))
        if cursor and cursor.fetchone():
            messagebox.showerror("Erreur", "Cet email est déjà utilisé")
            return
        
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        
        try:
            cursor = execute_query(self.connection, """
                INSERT INTO users (username, email, phone, password, user_type, created_at) 
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (username, email, phone, hashed_password, user_type, datetime.datetime.now()))
            
            if cursor:
                self.connection.commit()
                messagebox.showinfo("Inscription réussie", "Votre compte a été créé avec succès !")
                self.show_frame("login")
            else:
                messagebox.showerror("Erreur", "Erreur lors de l'inscription")
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de l'inscription: {str(e)}")
    
    def init_main_frame(self):
        frame = self.frames["main"]
        
        for widget in frame.winfo_children():
            widget.destroy()
        
        header_frame = tk.Frame(frame, bg="#333333", height=60)
        header_frame.pack(fill=tk.X)
        
        title_label = tk.Label(header_frame, text="SECURE PARK", font=("Arial", 16, "bold"), bg="#333333", fg="white")
        title_label.pack(side=tk.LEFT, padx=20)
        
        nav_frame = tk.Frame(header_frame, bg="#333333")
        nav_frame.pack(side=tk.LEFT, padx=20)
        
        if self.current_user_type == "admin":
            nav_buttons = [
                ("Accueil", lambda: self.show_frame("main")),
                ("Parkings", lambda: self.show_frame("search_parking")),
                ("Véhicules", lambda: self.show_frame("vehicles")),
                ("Administration", lambda: self.show_frame("admin")),
                ("Profil", lambda: self.show_frame("profile"))
            ]
        elif self.current_user_type == "manager":
            nav_buttons = [
                ("Accueil", lambda: self.show_frame("main")),
                ("Parkings", lambda: self.show_frame("search_parking")),
                ("Gérer Parking", lambda: self.show_frame("manage_parking")),
                ("Véhicules", lambda: self.show_frame("vehicles")),
                ("Profil", lambda: self.show_frame("profile"))
            ]
        else:
            nav_buttons = [
                ("Accueil", lambda: self.show_frame("main")),
                ("Parkings", lambda: self.show_frame("search_parking")),
                ("Véhicules", lambda: self.show_frame("vehicles")),
                ("Profil", lambda: self.show_frame("profile"))
            ]
        
        for text, command in nav_buttons:
            button = tk.Button(nav_frame, text=text, font=("Arial", 10), bg="#333333", fg="white", bd=0, padx=10, command=command)
            button.pack(side=tk.LEFT, padx=5)
        
        logout_button = tk.Button(header_frame, text="Déconnexion", font=("Arial", 10), bg="#f44336", fg="white", padx=10, command=self.logout)
        logout_button.pack(side=tk.RIGHT, padx=20)
        
        content_frame = tk.Frame(frame, bg="#f0f0f0")
        content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        welcome_label = tk.Label(content_frame, text=f"Bienvenue, {self.current_user[1]}!", font=("Arial", 18, "bold"), bg="#f0f0f0", fg="#333333")
        welcome_label.pack(pady=20)
        
        cards_frame = tk.Frame(content_frame, bg="#f0f0f0")
        cards_frame.pack(fill=tk.X, pady=20)
        
        card1 = tk.Frame(cards_frame, bg="white", bd=1, relief=tk.RAISED, padx=15, pady=15)
        card1.grid(row=0, column=0, padx=10, pady=10)
        
        cursor = execute_query(self.connection, "SELECT COUNT(*) FROM parkings")
        parking_count = cursor.fetchone()[0] if cursor else 0
        
        card1_title = tk.Label(card1, text="Parkings Disponibles", font=("Arial", 14, "bold"), bg="white")
        card1_title.pack()
        
        card1_count = tk.Label(card1, text=str(parking_count), font=("Arial", 24), bg="white", fg="#4CAF50")
        card1_count.pack(pady=10)
        
        card1_button = tk.Button(card1, text="Voir les parkings", bg="#4CAF50", fg="white", command=lambda: self.show_frame("search_parking"))
        card1_button.pack()
        
        card2 = tk.Frame(cards_frame, bg="white", bd=1, relief=tk.RAISED, padx=15, pady=15)
        card2.grid(row=0, column=1, padx=10, pady=10)
        
        cursor = execute_query(self.connection, "SELECT COUNT(*) FROM vehicles WHERE user_id = %s", (self.current_user[0],))
        vehicle_count = cursor.fetchone()[0] if cursor else 0
        
        card2_title = tk.Label(card2, text="Mes Véhicules", font=("Arial", 14, "bold"), bg="white")
        card2_title.pack()
        
        card2_count = tk.Label(card2, text=str(vehicle_count), font=("Arial", 24), bg="white", fg="#2196F3")
        card2_count.pack(pady=10)
        
        card2_button = tk.Button(card2, text="Gérer mes véhicules", bg="#2196F3", fg="white", command=lambda: self.show_frame("vehicles"))
        card2_button.pack()
        
        card3 = tk.Frame(cards_frame, bg="white", bd=1, relief=tk.RAISED, padx=15, pady=15)
        card3.grid(row=0, column=2, padx=10, pady=10)
        
        cursor = execute_query(self.connection, "SELECT COUNT(*) FROM reservations WHERE user_id = %s AND status = 'active'", (self.current_user[0],))
        reservation_count = cursor.fetchone()[0] if cursor else 0
        
        card3_title = tk.Label(card3, text="Réservations Actives", font=("Arial", 14, "bold"), bg="white")
        card3_title.pack()
        
        card3_count = tk.Label(card3, text=str(reservation_count), font=("Arial", 24), bg="white", fg="#FF9800")
        card3_count.pack(pady=10)
        
        card3_button = tk.Button(card3, text="Voir mes réservations", bg="#FF9800", fg="white", command=lambda: self.show_reservation_history())
        card3_button.pack()
        
        notifications_frame = tk.Frame(content_frame, bg="#f0f0f0")
        notifications_frame.pack(fill=tk.X, pady=20)
        
        notifications_label = tk.Label(notifications_frame, text="Notifications récentes", font=("Arial", 14, "bold"), bg="#f0f0f0")
        notifications_label.pack(anchor=tk.W)
        
        notifications_list = tk.Frame(notifications_frame, bg="#f0f0f0")
        notifications_list.pack(fill=tk.X, pady=10)
        
        cursor = execute_query(self.connection, "SELECT message, created_at, type, is_read FROM notifications WHERE user_id = %s ORDER BY created_at DESC LIMIT 5", (self.current_user[0],))
        notifications = cursor.fetchall() if cursor else []
        
        if notifications:
            for message, created_at, type, is_read in notifications:
                notification_bg = "#e8f5e9" if is_read else "#ffffff"
                notification_frame = tk.Frame(notifications_list, bg=notification_bg, bd=1, relief=tk.SOLID)
                notification_frame.pack(fill=tk.X, pady=5)
                
                icon_text = "📧" if type == "email" else "📱" if type == "sms" else "🔔"
                icon_label = tk.Label(notification_frame, text=icon_text, font=("Arial", 12), bg=notification_bg)
                icon_label.pack(side=tk.LEFT, padx=10, pady=10)
                
                message_label = tk.Label(notification_frame, text=message, font=("Arial", 10), bg=notification_bg, anchor=tk.W)
                message_label.pack(side=tk.LEFT, padx=10, pady=10, fill=tk.X, expand=True)
                
                date_label = tk.Label(notification_frame, text=str(created_at), font=("Arial", 8), bg=notification_bg, fg="#888888")
                date_label.pack(side=tk.RIGHT, padx=10, pady=10)
        else:
            no_notif_label = tk.Label(notifications_list, text="Aucune notification récente", 
                                    font=("Arial", 10, "italic"), bg="#f0f0f0", fg="#888888")
            no_notif_label.pack(pady=10)
    
    def init_vehicles_frame(self):
        """Initialise l'écran de gestion des véhicules"""
        frame = self.frames["vehicles"]
        
        # Nettoyer le frame
        for widget in frame.winfo_children():
            widget.destroy()
        
        # En-tête avec barre de navigation (similaire à main_frame)
        header_frame = tk.Frame(frame, bg="#333333", height=60)
        header_frame.pack(fill=tk.X)
        
        # Logo/Titre
        title_label = tk.Label(header_frame, text="SECURE PARK", font=("Arial", 16, "bold"), bg="#333333", fg="white")
        title_label.pack(side=tk.LEFT, padx=20)
        
        # Bouton retour
        back_button = tk.Button(header_frame, text="Retour", font=("Arial", 10), bg="#555555", fg="white", 
                               padx=10, command=lambda: self.show_frame("main"))
        back_button.pack(side=tk.LEFT, padx=5)
        
        # Bouton de déconnexion
        logout_button = tk.Button(header_frame, text="Déconnexion", font=("Arial", 10), bg="#f44336", fg="white", 
                                 padx=10, command=self.logout)
        logout_button.pack(side=tk.RIGHT, padx=20)
        
        # Contenu principal
        content_frame = tk.Frame(frame, bg="#f0f0f0")
        content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Titre
        title_label = tk.Label(content_frame, text="Gestion des Véhicules", 
                              font=("Arial", 18, "bold"), bg="#f0f0f0", fg="#333333")
        title_label.pack(pady=20)
        
        # Bouton d'ajout de véhicule
        add_button = tk.Button(content_frame, text="Ajouter un véhicule", font=("Arial", 12), 
                              bg="#4CAF50", fg="white", padx=15, pady=5, command=self.add_vehicle_dialog)
        add_button.pack(pady=10)
        
        # Liste des véhicules
        vehicles_frame = tk.Frame(content_frame, bg="#f0f0f0")
        vehicles_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # En-tête de la liste
        headers_frame = tk.Frame(vehicles_frame, bg="#e0e0e0")
        headers_frame.pack(fill=tk.X, pady=5)
        
        headers = ["Plaque", "Marque", "Modèle", "Couleur", "Actions"]
        widths = [150, 150, 150, 100, 200]
        
        for i, header in enumerate(headers):
            header_label = tk.Label(headers_frame, text=header, font=("Arial", 10, "bold"), 
                                  bg="#e0e0e0", width=widths[i]//10)
            header_label.grid(row=0, column=i, padx=5, pady=5)
        
        # Cadre pour la liste avec scrollbar
        list_container = tk.Frame(vehicles_frame)
        list_container.pack(fill=tk.BOTH, expand=True)
        
        # Canvas et scrollbar pour la liste
        canvas = tk.Canvas(list_container)
        scrollbar = tk.Scrollbar(list_container, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Récupérer les véhicules de l'utilisateur
        cursor = execute_query(self.connection, """
            SELECT id, plate_number, brand, model, color 
            FROM vehicles 
            WHERE user_id = %s
        """, (self.current_user[0],))
        
        vehicles = cursor.fetchall() if cursor else []
        
        if vehicles:
            for i, (vehicle_id, plate, brand, model, color) in enumerate(vehicles):
                row_bg = "#ffffff" if i % 2 == 0 else "#f5f5f5"
                row_frame = tk.Frame(scrollable_frame, bg=row_bg)
                row_frame.pack(fill=tk.X)
                
                plate_label = tk.Label(row_frame, text=plate, font=("Arial", 10), bg=row_bg, width=widths[0]//10)
                plate_label.grid(row=0, column=0, padx=5, pady=10)
                
                brand_label = tk.Label(row_frame, text=brand, font=("Arial", 10), bg=row_bg, width=widths[1]//10)
                brand_label.grid(row=0, column=1, padx=5, pady=10)
                
                model_label = tk.Label(row_frame, text=model, font=("Arial", 10), bg=row_bg, width=widths[2]//10)
                model_label.grid(row=0, column=2, padx=5, pady=10)
                
                color_label = tk.Label(row_frame, text=color, font=("Arial", 10), bg=row_bg, width=widths[3]//10)
                color_label.grid(row=0, column=3, padx=5, pady=10)
                
                actions_frame = tk.Frame(row_frame, bg=row_bg)
                actions_frame.grid(row=0, column=4, padx=5, pady=5)
                
                edit_button = tk.Button(actions_frame, text="Modifier", bg="#2196F3", fg="white", 
                                      command=lambda vid=vehicle_id: self.edit_vehicle_dialog(vid))
                edit_button.pack(side=tk.LEFT, padx=5)
                
                delete_button = tk.Button(actions_frame, text="Supprimer", bg="#f44336", fg="white", 
                                        command=lambda vid=vehicle_id: self.delete_vehicle(vid))
                delete_button.pack(side=tk.LEFT, padx=5)
        else:
            no_vehicle_label = tk.Label(scrollable_frame, text="Aucun véhicule enregistré", 
                                      font=("Arial", 12, "italic"), bg="#f0f0f0", fg="#888888")
            no_vehicle_label.pack(pady=20)
    
    def add_vehicle_dialog(self):
        """Affiche une boîte de dialogue pour ajouter un véhicule"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Ajouter un véhicule")
        dialog.geometry("400x350")
        dialog.configure(bg="#f0f0f0")
        dialog.transient(self.root)
        dialog.grab_set()
        
        form_frame = tk.Frame(dialog, bg="#f0f0f0")
        form_frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)
        
        plate_label = tk.Label(form_frame, text="Plaque d'immatriculation:", font=("Arial", 12), bg="#f0f0f0")
        plate_label.grid(row=0, column=0, sticky="w", pady=10)
        plate_var = tk.StringVar()
        plate_entry = tk.Entry(form_frame, textvariable=plate_var, font=("Arial", 12), width=20)
        plate_entry.grid(row=0, column=1, pady=10, padx=10)
        
        brand_label = tk.Label(form_frame, text="Marque:", font=("Arial", 12), bg="#f0f0f0")
        brand_label.grid(row=1, column=0, sticky="w", pady=10)
        brand_var = tk.StringVar()
        brand_entry = tk.Entry(form_frame, textvariable=brand_var, font=("Arial", 12), width=20)
        brand_entry.grid(row=1, column=1, pady=10, padx=10)
        
        model_label = tk.Label(form_frame, text="Modèle:", font=("Arial", 12), bg="#f0f0f0")
        model_label.grid(row=2, column=0, sticky="w", pady=10)
        model_var = tk.StringVar()
        model_entry = tk.Entry(form_frame, textvariable=model_var, font=("Arial", 12), width=20)
        model_entry.grid(row=2, column=1, pady=10, padx=10)
        
        color_label = tk.Label(form_frame, text="Couleur:", font=("Arial", 12), bg="#f0f0f0")
        color_label.grid(row=3, column=0, sticky="w", pady=10)
        color_var = tk.StringVar()
        color_entry = tk.Entry(form_frame, textvariable=color_var, font=("Arial", 12), width=20)
        color_entry.grid(row=3, column=1, pady=10, padx=10)
        
        button_frame = tk.Frame(dialog, bg="#f0f0f0")
        button_frame.pack(pady=20)
        
        save_button = tk.Button(button_frame, text="Enregistrer", bg="#4CAF50", fg="white", 
                               command=lambda: self.save_vehicle(None, plate_var.get(), brand_var.get(), 
                                                                   model_var.get(), color_var.get(), dialog))
        save_button.grid(row=0, column=0, padx=10)
        
        cancel_button = tk.Button(button_frame, text="Annuler", bg="#f44336", fg="white", 
                                 command=dialog.destroy)
        cancel_button.grid(row=0, column=1, padx=10)
    
    def edit_vehicle_dialog(self, vehicle_id):
        cursor = execute_query(self.connection, "SELECT plate_number, brand, model, color FROM vehicles WHERE id = %s", (vehicle_id,))
        vehicle = cursor.fetchone() if cursor else None
        
        if not vehicle:
            messagebox.showerror("Erreur", "Véhicule non trouvé")
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title("Modifier un véhicule")
        dialog.geometry("400x350")
        dialog.configure(bg="#f0f0f0")
        dialog.transient(self.root)
        dialog.grab_set()
        
        form_frame = tk.Frame(dialog, bg="#f0f0f0")
        form_frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)
        
        plate_label = tk.Label(form_frame, text="Plaque d'immatriculation:", font=("Arial", 12), bg="#f0f0f0")
        plate_label.grid(row=0, column=0, sticky="w", pady=10)
        plate_var = tk.StringVar(value=vehicle[0])
        plate_entry = tk.Entry(form_frame, textvariable=plate_var, font=("Arial", 12), width=20)
        plate_entry.grid(row=0, column=1, pady=10, padx=10)
        
        brand_label = tk.Label(form_frame, text="Marque:", font=("Arial", 12), bg="#f0f0f0")
        brand_label.grid(row=1, column=0, sticky="w", pady=10)
        brand_var = tk.StringVar(value=vehicle[1])
        brand_entry = tk.Entry(form_frame, textvariable=brand_var, font=("Arial", 12), width=20)
        brand_entry.grid(row=1, column=1, pady=10, padx=10)
        
        model_label = tk.Label(form_frame, text="Modèle:", font=("Arial", 12), bg="#f0f0f0")
        model_label.grid(row=2, column=0, sticky="w", pady=10)
        model_var = tk.StringVar(value=vehicle[2])
        model_entry = tk.Entry(form_frame, textvariable=model_var, font=("Arial", 12), width=20)
        model_entry.grid(row=2, column=1, pady=10, padx=10)
        
        color_label = tk.Label(form_frame, text="Couleur:", font=("Arial", 12), bg="#f0f0f0")
        color_label.grid(row=3, column=0, sticky="w", pady=10)
        color_var = tk.StringVar(value=vehicle[3])
        color_entry = tk.Entry(form_frame, textvariable=color_var, font=("Arial", 12), width=20)
        color_entry.grid(row=3, column=1, pady=10, padx=10)
        
        button_frame = tk.Frame(dialog, bg="#f0f0f0")
        button_frame.pack(pady=20)
        
        save_button = tk.Button(button_frame, text="Enregistrer", bg="#4CAF50", fg="white", 
                               command=lambda: self.save_vehicle(vehicle_id, plate_var.get(), brand_var.get(), 
                                                                   model_var.get(), color_var.get(), dialog))
        save_button.grid(row=0, column=0, padx=10)
        
        cancel_button = tk.Button(button_frame, text="Annuler", bg="#f44336", fg="white", 
                                 command=dialog.destroy)
        cancel_button.grid(row=0, column=1, padx=10)
    
    def save_vehicle(self, vehicle_id, plate, brand, model, color, dialog):
        if not all([plate, brand, model, color]):
            messagebox.showerror("Erreur", "Veuillez remplir tous les champs")
            return
        
        try:
            if vehicle_id:  # Modification
                execute_query(self.connection, "UPDATE vehicles SET plate_number = %s, brand = %s, model = %s, color = %s WHERE id = %s", 
                              (plate, brand, model, color, vehicle_id))
                self.connection.commit()
                messagebox.showinfo("Succès", "Véhicule modifié avec succès")
            else:  # Ajout
                execute_query(self.connection, "INSERT INTO vehicles (user_id, plate_number, brand, model, color) VALUES (%s, %s, %s, %s, %s)", 
                              (self.current_user[0], plate, brand, model, color))
                self.connection.commit()
                messagebox.showinfo("Succès", "Véhicule ajouté avec succès")
            
            dialog.destroy()
            self.init_vehicles_frame()
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de l'enregistrement: {str(e)}")
    
    def delete_vehicle(self, vehicle_id):
        if messagebox.askyesno("Confirmation", "Êtes-vous sûr de vouloir supprimer ce véhicule?"):
            try:
                execute_query(self.connection, "DELETE FROM vehicles WHERE id = %s", (vehicle_id,))
                self.connection.commit()
                messagebox.showinfo("Succès", "Véhicule supprimé avec succès")
                self.init_vehicles_frame()
            except Exception as e:
                messagebox.showerror("Erreur", f"Erreur lors de la suppression: {str(e)}")
    
    def init_search_parking_frame(self):
        print("Initialisation du cadre de recherche de parking") 
        frame = self.frames["search_parking"]
        
        for widget in frame.winfo_children():
            widget.destroy()
        
        header_frame = tk.Frame(frame, bg="#333333", height=60)
        header_frame.pack(fill=tk.X)
        
        title_label = tk.Label(header_frame, text="SECURE PARK", font=("Arial", 16, "bold"), bg="#333333", fg="white")
        title_label.pack(side=tk.LEFT, padx=20)
        
        back_button = tk.Button(header_frame, text="Retour", font=("Arial", 10), bg="#555555", fg="white", 
                               padx=10, command=lambda: self.show_frame("main"))
        back_button.pack(side=tk.LEFT, padx=5)
        
        logout_button = tk.Button(header_frame, text="Déconnexion", font=("Arial", 10), bg="#f44336", fg="white", 
                                 padx=10, command=self.logout)
        logout_button.pack(side=tk.RIGHT, padx=20)
        
        content_frame = tk.Frame(frame, bg="#f0f0f0")
        content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        title_label = tk.Label(content_frame, text="Recherche de Parking", font=("Arial", 18, "bold"), bg="#f0f0f0", fg="#333333")
        title_label.pack(pady=10)
        
        search_frame = tk.Frame(content_frame, bg="#f0f0f0")
        search_frame.pack(fill=tk.X, pady=10)
        
        search_label = tk.Label(search_frame, text="Rechercher:", font=("Arial", 12), bg="#f0f0f0")
        search_label.pack(side=tk.LEFT, padx=5)
        
        self.search_var = tk.StringVar()
        search_entry = tk.Entry(search_frame, textvariable=self.search_var, font=("Arial", 12), width=30)
        search_entry.pack(side=tk.LEFT, padx=5)
        
        search_button = tk.Button(search_frame, text="Rechercher", bg="#4CAF50", fg="white", 
                                 command=self.search_parking)
        search_button.pack(side=tk.LEFT, padx=5)
        
        self.parkings_list_frame = tk.Frame(content_frame, bg="#f0f0f0")
        self.parkings_list_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        self.load_parkings()
    
    def search_parking(self):
        search_term = self.search_var.get().strip()
        
        for widget in self.parkings_list_frame.winfo_children():
            widget.destroy()
        
        if search_term:
            cursor = execute_query(self.connection, """
                SELECT id, name, address, total_spaces, available_spaces, price_per_hour 
                FROM parkings
                WHERE name LIKE %s OR address LIKE %s
            """, (f"%{search_term}%", f"%{search_term}%"))
        else:
            cursor = execute_query(self.connection, """
                SELECT id, name, address, total_spaces, available_spaces, price_per_hour 
                FROM parkings
            """)
        
        parkings = cursor.fetchall() if cursor else []
        
        if parkings:
            self.display_parkings(parkings)
        else:
            no_result_label = tk.Label(self.parkings_list_frame, text="Aucun parking trouvé", 
                                     font=("Arial", 12, "italic"), bg="#f0f0f0", fg="#888888")
            no_result_label.pack(pady=20)
    
    def load_parkings(self):
        for widget in self.parkings_list_frame.winfo_children():
            widget.destroy()
        
        cursor = execute_query(self.connection, """
            SELECT id, name, address, total_spaces, available_spaces, price_per_hour 
            FROM parkings
        """)
        
        parkings = cursor.fetchall() if cursor else []
        
        if parkings:
            self.display_parkings(parkings)
        else:
            no_parking_label = tk.Label(self.parkings_list_frame, text="Aucun parking disponible", 
                                      font=("Arial", 12, "italic"), bg="#f0f0f0", fg="#888888")
            no_parking_label.pack(pady=20)
    
    def display_parkings(self, parkings):
        """Affiche les parkings sous forme de cartes"""
        for i, (parking_id, name, address, total, available, price) in enumerate(parkings):
            parking_card = tk.Frame(self.parkings_list_frame, bg="white", bd=1, relief=tk.RAISED)
            parking_card.pack(fill=tk.X, pady=10, padx=5)
            
            name_label = tk.Label(parking_card, text=name, font=("Arial", 14, "bold"), bg="white")
            name_label.grid(row=0, column=0, sticky="w", padx=15, pady=5, columnspan=2)
            
            address_label = tk.Label(parking_card, text=address, font=("Arial", 10), bg="white", fg="#555555")
            address_label.grid(row=1, column=0, sticky="w", padx=15, pady=2, columnspan=2)
            
            spaces_label = tk.Label(parking_card, text=f"Places: {available}/{total}", font=("Arial", 10), bg="white")
            spaces_label.grid(row=2, column=0, sticky="w", padx=15, pady=2)
            
            price_label = tk.Label(parking_card, text=f"Prix: {price}€/heure", font=("Arial", 10), bg="white")
            price_label.grid(row=2, column=1, sticky="w", padx=15, pady=2)
            
            reserve_button = tk.Button(parking_card, text="Réserver", bg="#4CAF50", fg="white", 
                                    command=lambda pid=parking_id: self.init_reservation_frame(pid))
            reserve_button.grid(row=3, column=0, padx=15, pady=10, sticky="w")
            
            details_button = tk.Button(parking_card, text="Détails", bg="#2196F3", fg="white", 
                                    command=lambda pid=parking_id: self.show_parking_details(pid))
            details_button.grid(row=3, column=1, padx=15, pady=10, sticky="w")
    
    def init_profile_frame(self):
        """Initialise l'écran de profil utilisateur"""
        frame = self.frames["profile"]
        
        # Nettoyer le frame
        for widget in frame.winfo_children():
            widget.destroy()
        
        # En-tête avec barre de navigation
        header_frame = tk.Frame(frame, bg="#333333", height=60)
        header_frame.pack(fill=tk.X)
        
        # Logo/Titre
        title_label = tk.Label(header_frame, text="SECURE PARK", font=("Arial", 16, "bold"), bg="#333333", fg="white")
        title_label.pack(side=tk.LEFT, padx=20)
        
        # Bouton retour
        back_button = tk.Button(header_frame, text="Retour", font=("Arial", 10), bg="#555555", fg="white", 
                               padx=10, command=lambda: self.show_frame("main"))
        back_button.pack(side=tk.LEFT, padx=5)
        
        # Bouton de déconnexion
        logout_button = tk.Button(header_frame, text="Déconnexion", font=("Arial", 10), bg="#f44336", fg="white", 
                                 padx=10, command=self.logout)
        logout_button.pack(side=tk.RIGHT, padx=20)
        
        # Contenu principal
        content_frame = tk.Frame(frame, bg="#f0f0f0")
        content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Titre
        title_label = tk.Label(content_frame, text="Mon Profil", font=("Arial", 18, "bold"), bg="#f0f0f0", fg="#333333")
        title_label.pack(pady=20)
        
        cursor = execute_query(self.connection, """
            SELECT username, email, phone, user_type, created_at 
            FROM users WHERE id = %s
        """, (self.current_user[0],))
        
        user_info = cursor.fetchone() if cursor else None
        
        if user_info:
            profile_frame = tk.Frame(content_frame, bg="white", bd=1, relief=tk.RAISED)
            profile_frame.pack(fill=tk.X, pady=10, padx=20)
            
            avatar_frame = tk.Frame(profile_frame, bg="white", width=100, height=100)
            avatar_frame.grid(row=0, column=0, rowspan=4, padx=20, pady=20)
            
            avatar_label = tk.Label(avatar_frame, text="👤", font=("Arial", 48), bg="white")
            avatar_label.pack(expand=True, fill=tk.BOTH)
            
            username_label = tk.Label(profile_frame, text="Nom d'utilisateur:", font=("Arial", 12, "bold"), bg="white")
            username_label.grid(row=0, column=1, sticky="w", pady=5)
            username_value = tk.Label(profile_frame, text=user_info[0], font=("Arial", 12), bg="white")
            username_value.grid(row=0, column=2, sticky="w", pady=5, padx=10)
            
            email_label = tk.Label(profile_frame, text="Email:", font=("Arial", 12, "bold"), bg="white")
            email_label.grid(row=1, column=1, sticky="w", pady=5)
            email_value = tk.Label(profile_frame, text=user_info[1], font=("Arial", 12), bg="white")
            email_value.grid(row=1, column=2, sticky="w", pady=5, padx=10)
            
            phone_label = tk.Label(profile_frame, text="Téléphone:", font=("Arial", 12, "bold"), bg="white")
            phone_label.grid(row=2, column=1, sticky="w", pady=5)
            phone_value = tk.Label(profile_frame, text=user_info[2], font=("Arial", 12), bg="white")
            phone_value.grid(row=2, column=2, sticky="w", pady=5, padx=10)
            
            type_label = tk.Label(profile_frame, text="Type de compte:", font=("Arial", 12, "bold"), bg="white")
            type_label.grid(row=3, column=1, sticky="w", pady=5)
            type_value = tk.Label(profile_frame, text=user_info[3].capitalize(), font=("Arial", 12), bg="white")
            type_value.grid(row=3, column=2, sticky="w", pady=5, padx=10)
            
            created_label = tk.Label(profile_frame, text="Membre depuis:", font=("Arial", 12, "bold"), bg="white")
            created_label.grid(row=4, column=1, sticky="w", pady=5)
            created_value = tk.Label(profile_frame, text=str(user_info[4]), font=("Arial", 12), bg="white")
            created_value.grid(row=4, column=2, sticky="w", pady=5, padx=10)
            
            buttons_frame = tk.Frame(content_frame, bg="#f0f0f0")
            buttons_frame.pack(pady=20)
            
            edit_button = tk.Button(buttons_frame, text="Modifier le profil", font=("Arial", 12), 
                                  bg="#2196F3", fg="white", padx=15, pady=5, command=self.edit_profile_dialog)
            edit_button.grid(row=0, column=0, padx=10)
            
            password_button = tk.Button(buttons_frame, text="Changer le mot de passe", font=("Arial", 12), 
                                      bg="#FF9800", fg="white", padx=15, pady=5, command=self.change_password_dialog)
            password_button.grid(row=0, column=1, padx=10)
            
            history_label = tk.Label(content_frame, text="Historique des réservations", 
                                   font=("Arial", 14, "bold"), bg="#f0f0f0")
            history_label.pack(anchor=tk.W, pady=10, padx=20)
            
            history_frame = tk.Frame(content_frame, bg="#f0f0f0")
            history_frame.pack(fill=tk.BOTH, expand=True, padx=20)
            
            headers_frame = tk.Frame(history_frame, bg="#e0e0e0")
            headers_frame.pack(fill=tk.X)
            
            headers = ["Parking", "Date", "Durée", "Coût", "Statut"]
            widths = [200, 150, 100, 100, 100]
            
            for i, header in enumerate(headers):
                header_label = tk.Label(headers_frame, text=header, font=("Arial", 10, "bold"), 
                                      bg="#e0e0e0", width=widths[i]//10)
                header_label.grid(row=0, column=i, padx=5, pady=5)
            
            cursor = execute_query(self.connection, """
                SELECT p.name, r.start_time, r.duration_hours, r.total_cost, r.status 
                FROM reservations r
                JOIN parkings p ON r.parking_id = p.id
                WHERE r.user_id = %s
                ORDER BY r.start_time DESC
                LIMIT 5
            """, (self.current_user[0],))
            
            reservations = cursor.fetchall() if cursor else []
            
            if reservations:
                for i, (parking, start_time, duration, cost, status) in enumerate(reservations):
                    row_bg = "#ffffff" if i % 2 == 0 else "#f5f5f5"
                    row_frame = tk.Frame(history_frame, bg=row_bg)
                    row_frame.pack(fill=tk.X)
                    
                    parking_label = tk.Label(row_frame, text=parking, font=("Arial", 10), bg=row_bg, width=widths[0]//10)
                    parking_label.grid(row=0, column=0, padx=5, pady=10)
                    
                    date_label = tk.Label(row_frame, text=str(start_time), font=("Arial", 10), bg=row_bg, width=widths[1]//10)
                    date_label.grid(row=0, column=1, padx=5, pady=10)
                    
                    duration_label = tk.Label(row_frame, text=f"{duration}h", font=("Arial", 10), bg=row_bg, width=widths[2]//10)
                    duration_label.grid(row=0, column=2, padx=5, pady=10)
                    
                    cost_label = tk.Label(row_frame, text=f"{cost}€", font=("Arial", 10), bg=row_bg, width=widths[3]//10)
                    cost_label.grid(row=0, column=3, padx=5, pady=10)
                    
                    status_bg = "#e8f5e9" if status == "completed" else "#fff9c4" if status == "active" else "#ffebee"
                    status_label = tk.Label(row_frame, text=status.capitalize(), font=("Arial", 10), 
                                          bg=status_bg, width=widths[4]//10)
                    status_label.grid(row=0, column=4, padx=5, pady=10)
            else:
                no_history_label = tk.Label(history_frame, text="Aucune réservation trouvée", 
                                          font=("Arial", 12, "italic"), bg="#f0f0f0", fg="#888888")
                no_history_label.pack(pady=20)
        else:
            error_label = tk.Label(content_frame, text="Erreur lors du chargement du profil", 
                                 font=("Arial", 12), bg="#f0f0f0", fg="#f44336")
            error_label.pack(pady=20)
    
    def edit_profile_dialog(self):
        cursor = execute_query(self.connection, """
            SELECT username, email, phone FROM users WHERE id = %s
        """, (self.current_user[0],))
        
        user_info = cursor.fetchone() if cursor else None
        
        if not user_info:
            messagebox.showerror("Erreur", "Impossible de récupérer les informations du profil")
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title("Modifier le profil")
        dialog.geometry("400x300")
        dialog.configure(bg="#f0f0f0")
        dialog.transient(self.root)
        dialog.grab_set()
        
        form_frame = tk.Frame(dialog, bg="#f0f0f0")
        form_frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)
        
        username_label = tk.Label(form_frame, text="Nom d'utilisateur:", font=("Arial", 12), bg="#f0f0f0")
        username_label.grid(row=0, column=0, sticky="w", pady=10)
        
        username_var = tk.StringVar(value=user_info[0])
        username_entry = tk.Entry(form_frame, textvariable=username_var, font=("Arial", 12), width=20)
        username_entry.grid(row=0, column=1, pady=10, padx=10)
        
        email_label = tk.Label(form_frame, text="Email:", font=("Arial", 12), bg="#f0f0f0")
        email_label.grid(row=1, column=0, sticky="w", pady=10)
        
        email_var = tk.StringVar(value=user_info[1])
        email_entry = tk.Entry(form_frame, textvariable=email_var, font=("Arial", 12), width=20)
        email_entry.grid(row=1, column=1, pady=10, padx=10)
        
        phone_label = tk.Label(form_frame, text="Téléphone:", font=("Arial", 12), bg="#f0f0f0")
        phone_label.grid(row=2, column=0, sticky="w", pady=10)
        
        phone_var = tk.StringVar(value=user_info[2])
        phone_entry = tk.Entry(form_frame, textvariable=phone_var, font=("Arial", 12), width=20)
        phone_entry.grid(row=2, column=1, pady=10, padx=10)
        
        button_frame = tk.Frame(dialog, bg="#f0f0f0")
        button_frame.pack(pady=20)
        
        save_button = tk.Button(button_frame, text="Enregistrer", bg="#4CAF50", fg="white", 
                               command=lambda: self.save_profile(username_var.get(), email_var.get(), 
                                                                   phone_var.get(), dialog))
        save_button.grid(row=0, column=0, padx=10)
        
        cancel_button = tk.Button(button_frame, text="Annuler", bg="#f44336", fg="white", 
                                 command=dialog.destroy)
        cancel_button.grid(row=0, column=1, padx=10)
    
    def save_profile(self, username, email, phone, dialog):
        if not all([username, email, phone]):
            messagebox.showerror("Erreur", "Veuillez remplir tous les champs")
            return
        
        if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            messagebox.showerror("Erreur", "Format d'email invalide")
            return
        
        try:
            execute_query(self.connection, """
                UPDATE users 
                SET username = %s, email = %s, phone = %s 
                WHERE id = %s
            """, (username, email, phone, self.current_user[0]))
            
            self.connection.commit()
            self.current_user = (self.current_user[0], username, email, self.current_user_type)
            messagebox.showinfo("Succès", "Profil mis à jour avec succès")
            dialog.destroy()
            self.init_profile_frame()
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de la mise à jour: {str(e)}")
    
    def change_password_dialog(self):
        dialog = tk.Toplevel(self.root)
        dialog.title("Changer le mot de passe")
        dialog.geometry("400x250")
        dialog.configure(bg="#f0f0f0")
        dialog.transient(self.root)
        dialog.grab_set()
        
        form_frame = tk.Frame(dialog, bg="#f0f0f0")
        form_frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)
        
        old_password_label = tk.Label(form_frame, text="Ancien mot de passe:", font=("Arial", 12), bg="#f0f0f0")
        old_password_label.grid(row=0, column=0, sticky="w", pady=10)
        
        old_password_var = tk.StringVar()
        old_password_entry = tk.Entry(form_frame, textvariable=old_password_var, font=("Arial", 12), width=20, show="*")
        old_password_entry.grid(row=0, column=1, pady=10, padx=10)
        
        new_password_label = tk.Label(form_frame, text="Nouveau mot de passe:", font=("Arial", 12), bg="#f0f0f0")
        new_password_label.grid(row=1, column=0, sticky="w", pady=10)
        
        new_password_var = tk.StringVar()
        new_password_entry = tk.Entry(form_frame, textvariable=new_password_var, font=("Arial", 12), width=20, show="*")
        new_password_entry.grid(row=1, column=1, pady=10, padx=10)
        
        confirm_password_label = tk.Label(form_frame, text="Confirmer mot de passe:", font=("Arial", 12), bg="#f0f0f0")
        confirm_password_label.grid(row=2, column=0, sticky="w", pady=10)
        
        confirm_password_var = tk.StringVar()
        confirm_password_entry = tk.Entry(form_frame, textvariable=confirm_password_var, font=("Arial", 12), width=20, show="*")
        confirm_password_entry.grid(row=2, column=1, pady=10, padx=10)
        
        button_frame = tk.Frame(dialog, bg="#f0f0f0")
        button_frame.pack(pady=20)
        
        save_button = tk.Button(button_frame, text="Enregistrer", bg="#4CAF50", fg="white", 
                               command=lambda: self.save_password(old_password_var.get(), new_password_var.get(), 
                                                                    confirm_password_var.get(), dialog))
        save_button.grid(row=0, column=0, padx=10)
        
        cancel_button = tk.Button(button_frame, text="Annuler", bg="#f44336", fg="white", 
                                 command=dialog.destroy)
        cancel_button.grid(row=0, column=1, padx=10)
    
    def save_password(self, old_password, new_password, confirm_password, dialog):
        if not all([old_password, new_password, confirm_password]):
            messagebox.showerror("Erreur", "Veuillez remplir tous les champs")
            return
        
        if new_password != confirm_password:
            messagebox.showerror("Erreur", "Les mots de passe ne correspondent pas")
            return
        
        if len(new_password) < 8:
            messagebox.showerror("Erreur", "Le mot de passe doit contenir au moins 8 caractères")
            return
        
        hashed_old_password = hashlib.sha256(old_password.encode()).hexdigest()
        
        # Vérifier l'ancien mot de passe
        cursor = execute_query(self.connection, "SELECT id FROM users WHERE id = %s AND password = %s", 
                               (self.current_user[0], hashed_old_password))
        
        if not cursor.fetchone():
            messagebox.showerror("Erreur", "Ancien mot de passe incorrect")
            return
        
        hashed_new_password = hashlib.sha256(new_password.encode()).hexdigest()
        
        try:
            execute_query(self.connection, "UPDATE users SET password = %s WHERE id = %s", 
                          (hashed_new_password, self.current_user[0]))
            self.connection.commit()
            messagebox.showinfo("Succès", "Mot de passe changé avec succès")
            dialog.destroy()
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de la mise à jour: {str(e)}")
    
    def logout(self):
        """Déconnexion de l'utilisateur"""
        self.current_user = None
        self.current_user_type = None
        self.show_frame("welcome")
    
    def show_parking_details(self, parking_id):
        """Affiche les détails d'un parking"""
        details_frame = tk.Toplevel(self.root)
        details_frame.title("Détails du Parking")
        details_frame.geometry("400x300")
        details_frame.configure(bg="#f0f0f0")
        
        cursor = execute_query(self.connection, "SELECT * FROM parkings WHERE id = %s", (parking_id,))
        parking = cursor.fetchone() if cursor else None
        
        if parking:
            name, address, total_spaces, available_spaces, price_per_hour = parking[1:6]
            
            details_label = tk.Label(details_frame, text=f"{name}", font=("Arial", 16, "bold"), bg="#f0f0f0")
            details_label.pack(pady=10)
            
            address_label = tk.Label(details_frame, text=f"Adresse: {address}", font=("Arial", 12), bg="#f0f0f0")
            address_label.pack(pady=5)
            
            spaces_label = tk.Label(details_frame, text=f"Total: {total_spaces}, Disponibles: {available_spaces}", font=("Arial", 12), bg="#f0f0f0")
            spaces_label.pack(pady=5)
            
            price_label = tk.Label(details_frame, text=f"Prix: {price_per_hour}€/heure", font=("Arial", 12), bg="#f0f0f0")
            price_label.pack(pady=5)
            
            close_button = tk.Button(details_frame, text="Fermer", command=details_frame.destroy)
            close_button.pack(pady=20)

    def init_reservation_frame(self, parking_id):
        """Initialise l'écran de réservation pour un parking spécifique"""
        # Récupérer les informations sur le parking
        cursor = execute_query(self.connection, "SELECT name, price_per_hour FROM parkings WHERE id = %s", (parking_id,))
        parking_info = cursor.fetchone()

        if not parking_info:
            messagebox.showerror("Erreur", "Parking non trouvé.")
            return

        parking_name, price_per_hour = parking_info

        # Créer une boîte de dialogue pour la réservation
        dialog = tk.Toplevel(self.root)
        dialog.title("Réservation de Parking")
        dialog.geometry("300x250")
        dialog.configure(bg="#f0f0f0")

        # Afficher les informations sur le parking
        tk.Label(dialog, text=f"Parking: {parking_name}", font=("Arial", 14), bg="#f0f0f0").pack(pady=10)
        tk.Label(dialog, text=f"Prix: {price_per_hour}€/heure", font=("Arial", 14), bg="#f0f0f0").pack(pady=10)

        # Durée de réservation
        duration_frame = tk.Frame(dialog, bg="#f0f0f0")
        duration_frame.pack(pady=10)

        tk.Label(duration_frame, text="Durée (heures):", bg="#f0f0f0").pack(side=tk.LEFT)
        self.duration_var = tk.IntVar(value=1)
        duration_entry = tk.Entry(duration_frame, textvariable=self.duration_var, width=5)
        duration_entry.pack(side=tk.LEFT)

        # Bouton de réservation
        reserve_button = tk.Button(dialog, text="Réserver", bg="#4CAF50", fg="white", 
                                    command=lambda: self.make_reservation(parking_id, self.duration_var.get(), dialog))
        reserve_button.pack(pady=20)

        close_button = tk.Button(dialog, text="Annuler", command=dialog.destroy)
        close_button.pack(pady=5)
        
    def init_admin_frame(self):
        frame = self.frames["admin"]
        
        # Nettoyer le frame
        for widget in frame.winfo_children():
            widget.destroy()
        
        header_frame = tk.Frame(frame, bg="#333333", height=60)
        header_frame.pack(fill=tk.X)
        
        title_label = tk.Label(header_frame, text="SECURE PARK - Administration", font=("Arial", 16, "bold"), bg="#333333", fg="white")
        title_label.pack(side=tk.LEFT, padx=20)
        
        back_button = tk.Button(header_frame, text="Retour", font=("Arial", 10), bg="#555555", fg="white", 
                                padx=10, command=lambda: self.show_frame("main"))
        back_button.pack(side=tk.LEFT, padx=5)
        
        logout_button = tk.Button(header_frame, text="Déconnexion", font=("Arial", 10), bg="#f44336", fg="white", 
                                padx=10, command=self.logout)
        logout_button.pack(side=tk.RIGHT, padx=20)
        
        content_frame = tk.Frame(frame, bg="#f0f0f0")
        content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Section de gestion des utilisateurs
        user_section = tk.Label(content_frame, text="Gestion des Utilisateurs", font=("Arial", 18, "bold"), bg="#f0f0f0", fg="#333333")
        user_section.pack(pady=10)

        add_user_button = tk.Button(content_frame, text="Ajouter un Utilisateur", bg="#4CAF50", fg="white", 
                                    command=self.add_user_dialog)
        add_user_button.pack(pady=5)

        users_frame = tk.Frame(content_frame, bg="#f0f0f0")
        users_frame.pack(fill=tk.BOTH, expand=True, pady=10)

        self.load_users(users_frame)  # Charger les utilisateurs

        # Separator
        separator = tk.Frame(content_frame, height=20, bg="#f0f0f0")
        separator.pack()

        # Section de gestion des parkings
        parking_section = tk.Label(content_frame, text="Gestion des Parkings", font=("Arial", 18, "bold"), bg="#f0f0f0", fg="#333333")
        parking_section.pack(pady=10)

        add_parking_button = tk.Button(content_frame, text="Ajouter un Parking", bg="#4CAF50", fg="white", 
                                        command=self.add_parking_dialog)
        add_parking_button.pack(pady=5)
        
        manage_parkings_button = tk.Button(content_frame, text="Gérer les Parkings", bg="#2196F3", fg="white", 
                                            command=self.load_parking)
        manage_parkings_button.pack(pady=5)

    def load_users(self, frame):
        # Nettoyer la liste
        for widget in frame.winfo_children():
            widget.destroy()
        
        cursor = execute_query(self.connection, "SELECT id, username, email, phone, user_type FROM users")
        users = cursor.fetchall() if cursor else []

        headers_frame = tk.Frame(frame, bg="#e0e0e0")
        headers_frame.pack(fill=tk.X)

        headers = ["ID", "Nom d'utilisateur", "Email", "Téléphone", "Type", "Actions"]
        for header in headers:
            header_label = tk.Label(headers_frame, text=header, font=("Arial", 10, "bold"), bg="#e0e0e0", padx=10)
            header_label.pack(side=tk.LEFT, padx=5, pady=5)

        for user in users:
            user_id, username, email, phone, user_type = user
            
            user_row = tk.Frame(frame, bg="#ffffff")
            user_row.pack(fill=tk.X, padx=5, pady=5)

            tk.Label(user_row, text=user_id, bg="#ffffff", padx=15).pack(side=tk.LEFT)
            tk.Label(user_row, text=username, bg="#ffffff", padx=15).pack(side=tk.LEFT)
            tk.Label(user_row, text=email, bg="#ffffff", padx=15).pack(side=tk.LEFT)
            tk.Label(user_row, text=phone, bg="#ffffff", padx=15).pack(side=tk.LEFT)
            tk.Label(user_row, text=user_type, bg="#ffffff", padx=15).pack(side=tk.LEFT)

            actions_frame = tk.Frame(user_row, bg="#ffffff")
            actions_frame.pack(side=tk.RIGHT, padx=5)

            edit_button = tk.Button(actions_frame, text="Modifier", bg="#2196F3", fg="white", 
                                    command=lambda uid=user_id: self.edit_user_dialog(uid))
            edit_button.pack(side=tk.LEFT, padx=5)

            delete_button = tk.Button(actions_frame, text="Supprimer", bg="#f44336", fg="white", 
                                    command=lambda uid=user_id: self.delete_user(uid))
            delete_button.pack(side=tk.LEFT, padx=5)

    def add_user_dialog(self):
        dialog = tk.Toplevel(self.root)
        dialog.title("Ajouter un utilisateur")
        dialog.geometry("400x400")
        dialog.configure(bg="#f0f0f0")
        dialog.transient(self.root)
        dialog.grab_set()
        
        form_frame = tk.Frame(dialog, bg="#f0f0f0")
        form_frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)
        
        username_label = tk.Label(form_frame, text="Nom d'utilisateur:", font=("Arial", 12), bg="#f0f0f0")
        username_label.grid(row=0, column=0, sticky="w", pady=10)
        username_var = tk.StringVar()
        username_entry = tk.Entry(form_frame, textvariable=username_var, font=("Arial", 12))
        username_entry.grid(row=0, column=1, pady=10, padx=10)
        
        email_label = tk.Label(form_frame, text="Email:", font=("Arial", 12), bg="#f0f0f0")
        email_label.grid(row=1, column=0, sticky="w", pady=10)
        email_var = tk.StringVar()
        email_entry = tk.Entry(form_frame, textvariable=email_var, font=("Arial", 12))
        email_entry.grid(row=1, column=1, pady=10, padx=10)
        
        phone_label = tk.Label(form_frame, text="Téléphone:", font=("Arial", 12), bg="#f0f0f0")
        phone_label.grid(row=2, column=0, sticky="w", pady=10)
        phone_var = tk.StringVar()
        phone_entry = tk.Entry(form_frame, textvariable=phone_var, font=("Arial", 12))
        phone_entry.grid(row=2, column=1, pady=10, padx=10)
        
        password_label = tk.Label(form_frame, text="Mot de passe:", font=("Arial", 12), bg="#f0f0f0")
        password_label.grid(row=3, column=0, sticky="w", pady=10)
        password_var = tk.StringVar()
        password_entry = tk.Entry(form_frame, textvariable=password_var, show="*", font=("Arial", 12))
        password_entry.grid(row=3, column=1, pady=10, padx=10)
        
        user_type_label = tk.Label(form_frame, text="Type d'utilisateur:", bg="#f0f0f0")
        user_type_label.grid(row=4, column=0)
        user_type_var = tk.StringVar(value="client")
        client_radio = tk.Radiobutton(form_frame, text="Client", variable=user_type_var, value="client", bg="#f0f0f0")
        client_radio.grid(row=4, column=1, sticky="w")
        manager_radio = tk.Radiobutton(form_frame, text="Gestionnaire", variable=user_type_var, value="manager", bg="#f0f0f0")
        manager_radio.grid(row=4, column=1, sticky="e")

        button_frame = tk.Frame(dialog, bg="#f0f0f0")
        button_frame.pack(pady=20)

        save_button = tk.Button(button_frame, text="Enregistrer", bg="#4CAF50", fg="white", 
                            command=lambda: self.save_user(None, username_var.get(), email_var.get(), 
                                                            phone_var.get(), password_var.get(), user_type_var.get(), dialog))
        save_button.grid(row=0, column=0, padx=10)

        cancel_button = tk.Button(button_frame, text="Annuler", bg="#f44336", fg="white", 
                                command=dialog.destroy)
        cancel_button.grid(row=0, column=1, padx=10)
        
    def load_parking(self):
        """Charge et affiche tous les parkings dans l'interface d'administration."""
        content_frame = self.frames["admin"].winfo_children()[0]  # Utiliser le cadre de contenu

        # Nettoyer le cadre de contenu
        for widget in content_frame.winfo_children():
            widget.destroy()

        headers_frame = tk.Frame(content_frame, bg="#e0e0e0")
        headers_frame.pack(fill=tk.X)

        headers = ["ID", "Nom", "Adresse", "Actions"]
        for header in headers:
            header_label = tk.Label(headers_frame, text=header, font=("Arial", 10, "bold"), bg="#e0e0e0", padx=10)
            header_label.pack(side=tk.LEFT, padx=5, pady=5)

        # Récupérer les parkings
        cursor = execute_query(self.connection, "SELECT id, name, address FROM parkings")
        parkings = cursor.fetchall() if cursor else []

        for parking in parkings:
            parking_id, name, address = parking
            
            parking_row = tk.Frame(content_frame, bg="#ffffff")
            parking_row.pack(fill=tk.X, padx=5, pady=5)

            tk.Label(parking_row, text=parking_id, bg="#ffffff", padx=5).pack(side=tk.LEFT)
            tk.Label(parking_row, text=name, bg="#ffffff", padx=5).pack(side=tk.LEFT)
            tk.Label(parking_row, text=address, bg="#ffffff", padx=5).pack(side=tk.LEFT)

            actions_frame = tk.Frame(parking_row, bg="#ffffff")
            actions_frame.pack(side=tk.RIGHT, padx=5)

            edit_button = tk.Button(actions_frame, text="Modifier", bg="#2196F3", fg="white", 
                                    command=lambda pid=parking_id: self.edit_parking_dialog(pid))
            edit_button.pack(side=tk.LEFT, padx=5)

            delete_button = tk.Button(actions_frame, text="Supprimer", bg="#f44336", fg="white", 
                                    command=lambda pid=parking_id: self.delete_parking(pid))
            delete_button.pack(side=tk.LEFT, padx=5)

    def add_parking_dialog(self):
        """Affiche une boîte de dialogue pour ajouter un parking."""
        dialog = tk.Toplevel(self.root)
        dialog.title("Ajouter un Parking")
        dialog.geometry("400x400")
        dialog.configure(bg="#f0f0f0")
        dialog.transient(self.root)
        dialog.grab_set()
        
        form_frame = tk.Frame(dialog, bg="#f0f0f0")
        form_frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)

        name_label = tk.Label(form_frame, text="Nom:", font=("Arial", 12), bg="#f0f0f0")
        name_label.grid(row=0, column=0, sticky="w", pady=10)
        name_var = tk.StringVar()
        name_entry = tk.Entry(form_frame, textvariable=name_var, font=("Arial", 12))
        name_entry.grid(row=0, column=1, pady=10, padx=10)

        address_label = tk.Label(form_frame, text="Adresse:", font=("Arial", 12), bg="#f0f0f0")
        address_label.grid(row=1, column=0, sticky="w", pady=10)
        address_var = tk.StringVar()
        address_entry = tk.Entry(form_frame, textvariable=address_var, font=("Arial", 12))
        address_entry.grid(row=1, column=1, pady=10, padx=10)

        total_spaces_label = tk.Label(form_frame, text="Total des places:", font=("Arial", 12), bg="#f0f0f0")
        total_spaces_label.grid(row=2, column=0, sticky="w", pady=10)
        total_spaces_var = tk.IntVar()
        total_spaces_entry = tk.Entry(form_frame, textvariable=total_spaces_var, font=("Arial", 12))
        total_spaces_entry.grid(row=2, column=1, pady=10, padx=10)

        price_per_hour_label = tk.Label(form_frame, text="Prix par heure:", font=("Arial", 12), bg="#f0f0f0")
        price_per_hour_label.grid(row=3, column=0, sticky="w", pady=10)
        price_per_hour_var = tk.DoubleVar()
        price_per_hour_entry = tk.Entry(form_frame, textvariable=price_per_hour_var, font=("Arial", 12))
        price_per_hour_entry.grid(row=3, column=1, pady=10, padx=10)

        save_button = tk.Button(dialog, text="Enregistrer", bg="#4CAF50", fg="white", 
                                command=lambda: self.save_parking(None, name_var.get(), address_var.get(), 
                                                                   total_spaces_var.get(), price_per_hour_var.get(), dialog))
        save_button.pack(pady=10)

        cancel_button = tk.Button(dialog, text="Annuler", bg="#f44336", fg="white", command=dialog.destroy)
        cancel_button.pack(pady=10)

    def save_parking(self, parking_id, name, address, total_spaces, price_per_hour, dialog):
        if not all([name, address, total_spaces, price_per_hour]):
            messagebox.showerror("Erreur", "Veuillez remplir tous les champs")
            return
        
        try:
            if parking_id:  # Modification
                execute_query(self.connection, """
                    UPDATE parkings 
                    SET name = %s, address = %s, total_spaces = %s, price_per_hour = %s 
                    WHERE id = %s
                """, (name, address, total_spaces, price_per_hour, parking_id))
            else:  # Ajout
                execute_query(self.connection, """
                    INSERT INTO parkings (name, address, total_spaces, available_spaces, price_per_hour) 
                    VALUES (%s, %s, %s, %s, %s)
                """, (name, address, total_spaces, total_spaces, price_per_hour))
            
            self.connection.commit()
            messagebox.showinfo("Succès", "Parking enregistré avec succès")
            dialog.destroy()
            self.load_parkings()  # Recharge les parkings
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de l'enregistrement: {str(e)}")

    def edit_parking_dialog(self, parking_id):
        cursor = execute_query(self.connection, "SELECT name, address, total_spaces, price_per_hour FROM parkings WHERE id = %s", (parking_id,))
        parking = cursor.fetchone() if cursor else None
        
        if not parking:
            messagebox.showerror("Erreur", "Parking non trouvé")
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title("Modifier un Parking")
        dialog.geometry("400x400")
        dialog.configure(bg="#f0f0f0")
        dialog.transient(self.root)
        dialog.grab_set()
        
        form_frame = tk.Frame(dialog, bg="#f0f0f0")
        form_frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)

        name_label = tk.Label(form_frame, text="Nom:", font=("Arial", 12), bg="#f0f0f0")
        name_label.grid(row=0, column=0, sticky="w", pady=10)
        name_var = tk.StringVar(value=parking[0])
        name_entry = tk.Entry(form_frame, textvariable=name_var, font=("Arial", 12))
        name_entry.grid(row=0, column=1, pady=10, padx=10)

        address_label = tk.Label(form_frame, text="Adresse:", font=("Arial", 12), bg="#f0f0f0")
        address_label.grid(row=1, column=0, sticky="w", pady=10)
        address_var = tk.StringVar(value=parking[1])
        address_entry = tk.Entry(form_frame, textvariable=address_var, font=("Arial", 12))
        address_entry.grid(row=1, column=1, pady=10, padx=10)

        total_spaces_label = tk.Label(form_frame, text="Total des places:", font=("Arial", 12), bg="#f0f0f0")
        total_spaces_label.grid(row=2, column=0, sticky="w", pady=10)
        total_spaces_var = tk.IntVar(value=parking[2])
        total_spaces_entry = tk.Entry(form_frame, textvariable=total_spaces_var, font=("Arial", 12))
        total_spaces_entry.grid(row=2, column=1, pady=10, padx=10)

        price_per_hour_label = tk.Label(form_frame, text="Prix par heure:", font=("Arial", 12), bg="#f0f0f0")
        price_per_hour_label.grid(row=3, column=0, sticky="w", pady=10)
        price_per_hour_var = tk.DoubleVar(value=parking[3])
        price_per_hour_entry = tk.Entry(form_frame, textvariable=price_per_hour_var, font=("Arial", 12))
        price_per_hour_entry.grid(row=3, column=1, pady=10, padx=10)

        save_button = tk.Button(dialog, text="Enregistrer", bg="#4CAF50", fg="white", 
                                command=lambda: self.save_parking(parking_id, name_var.get(), address_var.get(), 
                                                                   total_spaces_var.get(), price_per_hour_var.get(), dialog))
        save_button.pack(pady=10)

        cancel_button = tk.Button(dialog, text="Annuler", bg="#f44336", fg="white", command=dialog.destroy)
        cancel_button.pack(pady=10)

    def delete_parking(self, parking_id):
        if messagebox.askyesno("Confirmation", "Êtes-vous sûr de vouloir supprimer ce parking?"):
            try:
                execute_query(self.connection, "DELETE FROM parkings WHERE id = %s", (parking_id,))
                self.connection.commit()
                messagebox.showinfo("Succès", "Parking supprimé avec succès")
                self.load_parkings()  # Recharge les parkings
            except Exception as e:
                messagebox.showerror("Erreur", f"Erreur lors de la suppression: {str(e)}")

    
    def show_reservation_history(self):
        print("Méthode show_reservation_history appelée")
        
        frame = self.frames["reservation_history"]
        for frame in self.frames.values():
            frame.pack_forget()
        
        frame.pack(fill=tk.BOTH, expand=True) 

        # Nettoyer le frame
        for widget in frame.winfo_children():
            widget.destroy()

        header_frame = tk.Frame(frame, bg="#333333", height=60)
        header_frame.pack(fill=tk.X)

        title_label = tk.Label(header_frame, text="Historique des Réservations", font=("Arial", 16, "bold"), bg="#333333", fg="white")
        title_label.pack(side=tk.LEFT, padx=20)

        back_button = tk.Button(header_frame, text="Retour", font=("Arial", 10), bg="#555555", fg="white", 
                                padx=10, command=lambda: self.show_frame("main"))
        back_button.pack(side=tk.LEFT, padx=5)

        content_frame = tk.Frame(frame, bg="#f0f0f0")
        content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        try:
            cursor = execute_query(self.connection, """
                SELECT p.name, r.start_time, r.duration_hours, r.total_cost, r.status 
                FROM reservations r
                JOIN parkings p ON r.parking_id = p.id
                WHERE r.user_id = %s
                ORDER BY r.start_time DESC
            """, (self.current_user[0],))

            reservations = cursor.fetchall() if cursor else []

            if reservations:
                for i, (parking_name, start_time, duration, total_cost, status) in enumerate(reservations):
                    row_frame = tk.Frame(content_frame, bg="#ffffff")
                    row_frame.pack(fill=tk.X, padx=5, pady=5)

                    tk.Label(row_frame, text=parking_name).pack(side=tk.LEFT, padx=10)
                    tk.Label(row_frame, text=str(start_time)).pack(side=tk.LEFT, padx=10)
                    tk.Label(row_frame, text=f"{duration}h").pack(side=tk.LEFT, padx=10)
                    tk.Label(row_frame, text=f"{total_cost}€").pack(side=tk.LEFT, padx=10)
                    tk.Label(row_frame, text=status.capitalize()).pack(side=tk.LEFT, padx=10)
            else:
                no_history_label = tk.Label(content_frame, text="Aucune réservation trouvée", 
                                            font=("Arial", 12), bg="#f0f0f0", fg="#888888")
                no_history_label.pack(pady=20)
        except Exception as e:
            print("Erreur lors de la récupération des réservations:", str(e))
            messagebox.showerror("Erreur", "Erreur lors de la récupération des réservations.")

    def edit_user_dialog(self, user_id):
        cursor = execute_query(self.connection, "SELECT username, email, phone, user_type FROM users WHERE id = %s", (user_id,))
        user = cursor.fetchone() if cursor else None
        
        if not user:
            messagebox.showerror("Erreur", "Utilisateur non trouvé")
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title("Modifier un utilisateur")
        dialog.geometry("400x400")
        dialog.configure(bg="#f0f0f0")
        dialog.transient(self.root)
        dialog.grab_set()
        
        form_frame = tk.Frame(dialog, bg="#f0f0f0")
        form_frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)
        
        username_label = tk.Label(form_frame, text="Nom d'utilisateur:", font=("Arial", 12), bg="#f0f0f0")
        username_label.grid(row=0, column=0, sticky="w", pady=10)
        username_var = tk.StringVar(value=user[0])
        username_entry = tk.Entry(form_frame, textvariable=username_var, font=("Arial", 12))
        username_entry.grid(row=0, column=1, pady=10, padx=10)
        
        email_label = tk.Label(form_frame, text="Email:", font=("Arial", 12), bg="#f0f0f0")
        email_label.grid(row=1, column=0, sticky="w", pady=10)
        email_var = tk.StringVar(value=user[1])
        email_entry = tk.Entry(form_frame, textvariable=email_var, font=("Arial", 12))
        email_entry.grid(row=1, column=1, pady=10, padx=10)
        
        phone_label = tk.Label(form_frame, text="Téléphone:", font=("Arial", 12), bg="#f0f0f0")
        phone_label.grid(row=2, column=0, sticky="w", pady=10)
        phone_var = tk.StringVar(value=user[2])
        phone_entry = tk.Entry(form_frame, textvariable=phone_var, font=("Arial", 12))
        phone_entry.grid(row=2, column=1, pady=10, padx=10)
        
        user_type_label = tk.Label(form_frame, text="Type d'utilisateur:", bg="#f0f0f0")
        user_type_label.grid(row=3, column=0)
        user_type_var = tk.StringVar(value=user[3])
        client_radio = tk.Radiobutton(form_frame, text="Client", variable=user_type_var, value="client", bg="#f0f0f0")
        client_radio.grid(row=3, column=1, sticky="w")
        manager_radio = tk.Radiobutton(form_frame, text="Gestionnaire", variable=user_type_var, value="manager", bg="#f0f0f0")
        manager_radio.grid(row=3, column=1, sticky="e")

        button_frame = tk.Frame(dialog, bg="#f0f0f0")
        button_frame.pack(pady=20)

        save_button = tk.Button(button_frame, text="Enregistrer", bg="#4CAF50", fg="white", 
                            command=lambda: self.save_user(user_id, username_var.get(), email_var.get(), 
                                                            phone_var.get(), None, user_type_var.get(), dialog))
        save_button.grid(row=0, column=0, padx=10)

        cancel_button = tk.Button(button_frame, text="Annuler", bg="#f44336", fg="white", 
                                command=dialog.destroy)
        cancel_button.grid(row=0, column=1, padx=10)

    def save_user(self, user_id, username, email, phone, password, user_type, dialog):
        if not all([username, email, phone, password]):
            messagebox.showerror("Erreur", "Veuillez remplir tous les champs")
            return
        
        if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            messagebox.showerror("Erreur", "Format d'email invalide")
            return
        
        try:
            if user_id:  # Modification
                query = "UPDATE users SET username = %s, email = %s, phone = %s, user_type = %s WHERE id = %s"
                params = (username, email, phone, user_type, user_id)
            else:  # Ajout
                hashed_password = hashlib.sha256(password.encode()).hexdigest()
                query = "INSERT INTO users (username, email, phone, password, user_type, created_at) VALUES (%s, %s, %s, %s, %s, %s)"
                params = (username, email, phone, hashed_password, user_type, datetime.datetime.now())
            
            execute_query(self.connection, query, params)
            self.connection.commit()
            messagebox.showinfo("Succès", "Utilisateur enregistré avec succès")
            dialog.destroy()
            self.load_users(dialog.winfo_parent())  # Recharge la liste des utilisateurs
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de l'enregistrement: {str(e)}")

    def delete_user(self, user_id):
        if messagebox.askyesno("Confirmation", "Êtes-vous sûr de vouloir supprimer cet utilisateur?"):
            try:
                execute_query(self.connection, "DELETE FROM users WHERE id = %s", (user_id,))
                self.connection.commit()
                messagebox.showinfo("Succès", "Utilisateur supprimé avec succès")
                self.load_users(self.frames["admin"].winfo_children()[1])  # Recharge la liste des utilisateurs
            except Exception as e:
                messagebox.showerror("Erreur", f"Erreur lors de la suppression: {str(e)}")
                
    def check_reservations(self):
        while True:
            # Vérifier les réservations qui doivent être libérées
            cursor = execute_query(self.connection, """
                SELECT id, parking_id, duration_hours, start_time FROM reservations 
                WHERE status = 'active'
            """)

            current_time = datetime.datetime.now()
            for reservation in cursor.fetchall():
                reservation_id, parking_id, duration_hours, start_time = reservation
                end_time = start_time + datetime.timedelta(hours=duration_hours)

                if current_time >= end_time:
                    # Libérer la place
                    execute_query(self.connection, """
                        UPDATE parkings 
                        SET available_spaces = available_spaces + 1 
                        WHERE id = %s
                    """, (parking_id,))
                    
                    # Mettre à jour la réservation
                    execute_query(self.connection, "UPDATE reservations SET status = 'completed' WHERE id = %s", (reservation_id,))
                    
                    # Envoyer notification (vous pouvez définir une méthode pour cela)
                    self.send_notification(reservation_id)
                    
            self.connection.commit()
            time.sleep(600)  # Vérifier toutes les 10 minutes
    
    def make_reservation(self, parking_id, duration, dialog):
        if duration <= 0:
            messagebox.showerror("Erreur", "La durée doit être supérieure à zéro")
            return

        try:
            # Récupérer le prix par heure et le nombre de places disponibles
            cursor = execute_query(self.connection, "SELECT price_per_hour, available_spaces FROM parkings WHERE id = %s", (parking_id,))
            parking_info = cursor.fetchone()

            if not parking_info:
                messagebox.showerror("Erreur", "Parking introuvable")
                return

            price_per_hour, available_spaces = parking_info

            if available_spaces <= 0:
                messagebox.showerror("Erreur", "Aucune place disponible pour ce parking.")
                return

            total_cost = price_per_hour * duration

            # Insérer la réservation
            execute_query(self.connection, """
                INSERT INTO reservations (user_id, parking_id, duration_hours, total_cost, status) 
                VALUES (%s, %s, %s, %s, %s)
            """, (self.current_user[0], parking_id, duration, total_cost, "active"))

            # Mettre à jour le nombre de places disponibles
            new_available_spaces = available_spaces - 1
            execute_query(self.connection, "UPDATE parkings SET available_spaces = %s WHERE id = %s", (new_available_spaces, parking_id))

            self.connection.commit()
            messagebox.showinfo("Succès", "Réservation effectuée avec succès!")
            dialog.destroy()  # Fermer la boîte de dialogue
            self.show_frame("main")

        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de la réservation: {str(e)}")
            
    def send_notification(self, reservation_id):
        cursor = execute_query(self.connection, "SELECT user_id FROM reservations WHERE id = %s", (reservation_id,))
        user_id = cursor.fetchone()[0]

        # Envoyer une notification au user (ex. par email ou autre)
        # Vous pouvez définir votre propre logique de notification ici
        print(f"Notification envoyée à l'utilisateur {user_id} pour la réservation {reservation_id}.")
            
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    root = tk.Tk()
    app = SecureParkApp(root)
    app.run()