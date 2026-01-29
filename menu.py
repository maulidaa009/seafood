import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, font
from datetime import datetime
import json
import os

class SeafoodRestaurantApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Seafood Delight - Restoran Pesisir")
        self.root.geometry("900x700")
        self.root.resizable(False, False)
        
        # Warna tema pantai
        self.colors = {
            "ocean_blue": "#acc8e9",
            "deep_blue": "#20262c",
            "medium_blue": "#9bb2ca",
            "baby_blue": "#e0f7fa",
            "sky_blue": "#b3e5fc",
            "sand": "#f5e6d3",
            "light_sand": "#fff8e1",
            "coral": "#778daa",
            "seaweed": "#0f0b29",
            "white": "#ffffff",
            "gold": "#aeadec"
        }
        
        # Data restoran
        self.table_number = tk.StringVar(value="1")
        self.current_order = []
        self.order_history = []
        
        # Menu makanan
        self.menu_items = [
            {"name": "Kepiting Saus Padang", "price": 85000, "category": "Seafood", "desc": "Kepiting segar dimasak dengan bumbu padang khas"},
            {"name": "Udang Goreng Tepung", "price": 65000, "category": "Seafood", "desc": "Udang besar goreng tepung renyah"},
            {"name": "Ikan Bakar Gurame", "price": 75000, "category": "Fish", "desc": "Ikan gurame bakar bumbu rujak"},
            {"name": "Cumi Saus Tiram", "price": 60000, "category": "Seafood", "desc": "Cumi segar dengan saus tiram spesial"},
            {"name": "Kerang Saus Pedas", "price": 55000, "category": "Shellfish", "desc": "Kerang darah dimasak saus pedas"},
            {"name": "Lobster Panggang", "price": 150000, "category": "Premium", "desc": "Lobster segar panggang mentega"},
            {"name": "Paket Nasi Putih", "price": 8000, "category": "Side", "desc": "Nasi putih pulen"},
            {"name": "Es Kelapa Muda", "price": 15000, "category": "Drink", "desc": "Kelapa muda segar + sirup"},
            {"name": "Jus Alpukat", "price": 18000, "category": "Drink", "desc": "Jus alpukat kocok susu"},
            {"name": "Es Teh Manis", "price": 10000, "category": "Drink", "desc": "Teh tubruk + gula jawa"},
            {"name": "Puding Laut", "price": 12000, "category": "Dessert", "desc": "Puding rumput laut segar"},
            {"name": "Es Campur Seafood", "price": 25000, "category": "Dessert", "desc": "Es campur dengan jelly rumput laut"}
        ]
        
        # Setup UI
        self.create_gradient_background()
        self.create_header()
        self.create_container()
        self.show_home_page()
        
        # Load order history if exists
        self.load_order_history()
    
    def create_gradient_background(self):
        """Buat background gradasi bertema pantai"""
        self.canvas = tk.Canvas(self.root, width=900, height=700, highlightthickness=0)
        self.canvas.place(x=0, y=0)
        
        # Gradasi langit ke laut
        for i in range(350):
            color_value = int(224 - (i * 0.35))
            color = f'#{color_value:02x}{min(247, 224 + i//5):02x}{250:02x}'
            self.canvas.create_line(0, i, 900, i, fill=color)
        
        # Gradasi laut ke pasir
        for i in range(350, 550):
            blue_val = max(30, 93 - (i-350)//2)
            green_val = max(65, 166 - (i-350)//3)
            self.canvas.create_line(0, i, 900, i, fill=f'#{blue_val:02x}{green_val:02x}f7')
        
        # Pasir
        for i in range(550, 700):
            sand_base = 245 - (i-550)//10
            sand_var = sand_base + (i % 5)
            self.canvas.create_line(0, i, 900, i, fill=f'#{sand_var:02x}{sand_var-20:02x}{sand_var-30:02x}')
        
        # Gambar ombak sederhana
        for i in range(10):
            x = i * 90 + 45
            self.canvas.create_arc(x-30, 530, x+30, 560, start=0, extent=180, 
                                 outline=self.colors["white"], width=2, style=tk.ARC)
        
        # Gambar bintang laut dan kerang
        starfish_coords = [(100, 600), (750, 620), (300, 650), (600, 630), (450, 670)]
        for x, y in starfish_coords:
            self.canvas.create_polygon(
                x, y-10, x+8, y-3, x+10, y+8, x, y+5, x-10, y+8, x-8, y-3,
                fill="#a9aef7", outline="#292a3a", width=1
            )
        
        shell_coords = [(200, 630), (800, 650), (500, 610)]
        for x, y in shell_coords:
            self.canvas.create_oval(x-15, y-10, x+15, y+10, fill="#ffc107", outline="#5d4037")
            self.canvas.create_arc(x-10, y-8, x+10, y+8, start=30, extent=120, 
                                 fill="#424250", outline="#5d4037")
    
    def create_header(self):
        """Buat header dengan tema pantai"""
        header_frame = tk.Frame(self.root, bg=self.colors["ocean_blue"], height=100)
        header_frame.pack(fill="x")
        header_frame.pack_propagate(False)
        
        # Logo restoran
        logo_frame = tk.Frame(header_frame, bg=self.colors["ocean_blue"])
        logo_frame.pack(pady=10)
        
        # Gelombang dekoratif di header
        wave_canvas = tk.Canvas(header_frame, width=900, height=20, bg=self.colors["ocean_blue"], highlightthickness=0)
        wave_canvas.place(x=0, y=80)
        
        for i in range(0, 900, 30):
            wave_canvas.create_arc(i, 0, i+60, 40, start=180, extent=180, 
                                 outline=self.colors["baby_blue"], width=2, style=tk.ARC)
        
        # Teks logo dengan efek bayangan
        logo_text = tk.Label(
            logo_frame, 
            text="🌊 SEAFOOD DELIGHT 🌊",
            font=("Arial", 28, "bold"),
            bg=self.colors["ocean_blue"],
            fg=self.colors["white"]
        )
        logo_text.pack()
        
        tagline = tk.Label(
            logo_frame,
            text="Kelezatan Laut Segar untuk Keluarga Anda",
            font=("Arial", 14),
            bg=self.colors["ocean_blue"],
            fg=self.colors["sky_blue"]
        )
        tagline.pack()
    
    def create_container(self):
        """Buat container untuk halaman-halaman aplikasi"""
        self.container = tk.Frame(self.root, bg=self.colors["baby_blue"])
        self.container.pack(fill="both", expand=True, padx=20, pady=15)
    
    def clear_container(self):
        """Hapus semua widget di container"""
        for widget in self.container.winfo_children():
            widget.destroy()
    
    def show_home_page(self):
        """Tampilkan halaman utama"""
        self.clear_container()
        
        # Frame konten dengan bayangan
        content_frame = tk.Frame(self.container, bg=self.colors["white"], 
                               highlightbackground=self.colors["medium_blue"],
                               highlightthickness=2, borderwidth=5, relief="ridge")
        content_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Judul halaman
        title_frame = tk.Frame(content_frame, bg=self.colors["sand"], pady=15)
        title_frame.pack(fill="x")
        
        title = tk.Label(
            title_frame,
            text="Selamat Datang di Seafood Delight!",
            font=("Arial", 22, "bold"),
            bg=self.colors["sand"],
            fg=self.colors["ocean_blue"]
        )
        title.pack()
        
        subtitle = tk.Label(
            title_frame,
            text="Nikmati hidangan laut segar langsung dari nelayan lokal",
            font=("Arial", 12),
            bg=self.colors["sand"],
            fg=self.colors["seaweed"]
        )
        subtitle.pack()
        
        # Frame tombol aksi
        button_frame = tk.Frame(content_frame, bg=self.colors["white"], pady=30)
        button_frame.pack(fill="both", expand=True)
        
        # Tombol navigasi dengan ikon
        btn_config = {
            "font": ("Arial", 14, "bold"),
            "width": 25,
            "height": 3,
            "cursor": "hand2",
            "bd": 0,
            "relief": "flat"
        }
        
        # Tombol Lihat Menu
        menu_btn = tk.Button(
            button_frame,
            text="📖 LIHAT MENU",
            bg=self.colors["medium_blue"],
            fg=self.colors["white"],
            activebackground=self.colors["deep_blue"],
            activeforeground=self.colors["white"],
            command=self.show_menu_page,
            **btn_config
        )
        menu_btn.pack(pady=15)
        
        # Tombol Pesan Sekarang
        order_btn = tk.Button(
            button_frame,
            text="🛒 PESAN SEKARANG",
            bg=self.colors["coral"],
            fg=self.colors["white"],
            activebackground="#e65100",
            activeforeground=self.colors["white"],
            command=self.show_order_page,
            **btn_config
        )
        order_btn.pack(pady=15)
        
        # Tombol Kritik & Saran
        feedback_btn = tk.Button(
            button_frame,
            text="💬 KRITIK & SARAN",
            bg=self.colors["seaweed"],
            fg=self.colors["white"],
            activebackground="#1b5e20",
            activeforeground=self.colors["white"],
            command=self.show_feedback_page,
            **btn_config
        )
        feedback_btn.pack(pady=15)
        
        # Informasi restoran
        info_frame = tk.Frame(content_frame, bg=self.colors["light_sand"], 
                             highlightbackground=self.colors["sand"],
                             highlightthickness=1, padx=20, pady=15, 
                             borderwidth=2, relief="ridge")
        info_frame.pack(fill="x", padx=30, pady=20)
        
        info_title = tk.Label(
            info_frame,
            text="Tentang Restoran Kami",
            font=("Arial", 16, "bold"),
            bg=self.colors["light_sand"],
            fg=self.colors["ocean_blue"]
        )
        info_title.pack(pady=(0, 10))
        
        info_text = """Seafood Delight adalah restoran seafood premium yang menyajikan 
hidangan laut segar langsung dari nelayan lokal. Kami menggunakan 
bahan-bahan berkualitas tinggi dan bumbu rempah pilihan untuk 
menghadirkan cita rasa autentik yang memanjakan lidah Anda.
        
📍 Jl. Pantai Indah No. 123, Jakarta Utara
⏰ Buka: Senin-Minggu, 10:00 - 22:00 WIB
📞 Reservasi: (021) 555-1234"""
        
        info_label = tk.Label(
            info_frame,
            text=info_text,
            font=("Arial", 11),
            bg=self.colors["light_sand"],
            fg=self.colors["deep_blue"],
            justify="left",
            wraplength=500
        )
        info_label.pack()
        
        # Dekorasi bintang di footer halaman
        footer_frame = tk.Frame(content_frame, bg=self.colors["baby_blue"], height=40)
        footer_frame.pack(fill="x", side="bottom")
        
        stars = tk.Label(
            footer_frame,
            text="★ ✦ ✧ ★ ✦ ✧ ★ ✦ ✧ ★ ✦ ✧ ★ ✦ ✧ ★",
            font=("Arial", 16),
            bg=self.colors["baby_blue"],
            fg=self.colors["gold"]
        )
        stars.pack(pady=5)
    
    def show_menu_page(self):
        """Tampilkan halaman menu/pricelist"""
        self.clear_container()
        
        # Header halaman
        page_title = tk.Label(
            self.container,
            text="📖 DAFTAR MENU SEAFOOD DELIGHT",
            font=("Arial", 20, "bold"),
            bg=self.colors["baby_blue"],
            fg=self.colors["ocean_blue"],
            pady=10
        )
        page_title.pack()
        
        # Frame kategori
        category_frame = tk.Frame(self.container, bg=self.colors["baby_blue"])
        category_frame.pack(fill="x", padx=10, pady=5)
        
        categories = ["Semua", "Seafood", "Fish", "Shellfish", "Premium", "Side", "Drink", "Dessert"]
        for cat in categories:
            btn = tk.Button(
                category_frame,
                text=cat,
                font=("Arial", 10, "bold"),
                bg=self.colors["sky_blue"] if cat == "Semua" else self.colors["white"],
                fg=self.colors["ocean_blue"],
                relief="solid",
                borderwidth=1,
                padx=8,
                pady=3,
                cursor="hand2",
                command=lambda c=cat: self.filter_menu(c)
            )
            btn.pack(side="left", padx=5)
        
        # Canvas untuk scrolling menu
        menu_canvas = tk.Canvas(self.container, bg=self.colors["white"], 
                               highlightbackground=self.colors["medium_blue"],
                               highlightthickness=1, borderwidth=3, relief="ridge")
        menu_scrollbar = ttk.Scrollbar(self.container, orient="vertical", command=menu_canvas.yview)
        scrollable_frame = tk.Frame(menu_canvas, bg=self.colors["white"])
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: menu_canvas.configure(scrollregion=menu_canvas.bbox("all"))
        )
        
        menu_canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        menu_canvas.configure(yscrollcommand=menu_scrollbar.set)
        
        menu_canvas.pack(side="left", fill="both", expand=True, padx=(10, 0), pady=10)
        menu_scrollbar.pack(side="right", fill="y", pady=10)
        
        # Tampilkan menu items
        self.display_menu_items(scrollable_frame)
        
        # Tombol kembali
        back_btn = tk.Button(
            self.container,
            text="← Kembali ke Beranda",
            font=("Arial", 12, "bold"),
            bg=self.colors["ocean_blue"],
            fg=self.colors["white"],
            cursor="hand2",
            command=self.show_home_page,
            padx=15,
            pady=8
        )
        back_btn.pack(pady=10)
    
    def display_menu_items(self, parent_frame, category="Semua"):
        """Tampilkan item menu dalam grid"""
        # Hapus item lama
        for widget in parent_frame.winfo_children():
            widget.destroy()
        
        # Filter item berdasarkan kategori
        items_to_display = self.menu_items if category == "Semua" else [item for item in self.menu_items if item["category"] == category]
        
        if not items_to_display:
            empty_label = tk.Label(
                parent_frame,
                text="Tidak ada menu dalam kategori ini",
                font=("Arial", 14),
                bg=self.colors["white"],
                fg=self.colors["ocean_blue"],
                pady=20
            )
            empty_label.pack()
            return
        
        # Buat grid menu
        row = 0
        for idx, item in enumerate(items_to_display):
            # Frame untuk setiap item menu
            item_frame = tk.Frame(parent_frame, bg=self.colors["white"], 
                                highlightbackground=self.colors["sky_blue"],
                                highlightthickness=1, borderwidth=2, relief="ridge",
                                padx=15, pady=12)
            item_frame.grid(row=row, column=0, sticky="ew", padx=15, pady=10)
            parent_frame.grid_columnconfigure(0, weight=1)
            
            # Nama menu
            name_label = tk.Label(
                item_frame,
                text=f"{item['name']}",
                font=("Arial", 14, "bold"),
                bg=self.colors["white"],
                fg=self.colors["ocean_blue"],
                anchor="w"
            )
            name_label.pack(fill="x")
            
            # Deskripsi
            desc_label = tk.Label(
                item_frame,
                text=item["desc"],
                font=("Arial", 10),
                bg=self.colors["white"],
                fg=self.colors["deep_blue"],
                anchor="w",
                wraplength=600
            )
            desc_label.pack(fill="x", pady=(3, 5))
            
            # Harga dan tombol
            bottom_frame = tk.Frame(item_frame, bg=self.colors["white"])
            bottom_frame.pack(fill="x")
            
            price_label = tk.Label(
                bottom_frame,
                text=f"Rp {item['price']:,}",
                font=("Arial", 13, "bold"),
                bg=self.colors["white"],
                fg=self.colors["coral"]
            )
            price_label.pack(side="left")
            
            add_btn = tk.Button(
                bottom_frame,
                text="➕ Tambah",
                font=("Arial", 11, "bold"),
                bg=self.colors["seaweed"],
                fg=self.colors["white"],
                cursor="hand2",
                command=lambda i=item: self.add_to_order(i),
                padx=10,
                pady=3
            )
            add_btn.pack(side="right")
            
            row += 1
    
    def filter_menu(self, category):
        """Filter menu berdasarkan kategori"""
        # Dapatkan parent frame dari canvas
        canvas = self.container.winfo_children()[2]  # Canvas adalah anak ketiga
        scrollable_frame = canvas.winfo_children()[0]  # Frame dalam canvas
        
        self.display_menu_items(scrollable_frame, category)
    
    def add_to_order(self, item):
        """Tambah item ke pesanan"""
        # Cek apakah item sudah ada di pesanan
        found = False
        for order_item in self.current_order:
            if order_item["name"] == item["name"]:
                order_item["quantity"] += 1
                found = True
                break
        
        if not found:
            self.current_order.append({
                "name": item["name"],
                "price": item["price"],
                "quantity": 1,
                "category": item["category"]
            })
        
        messagebox.showinfo("Berhasil!", f"{item['name']} ditambahkan ke pesanan!")
    
    def show_order_page(self):
        """Tampilkan halaman pemesanan"""
        self.clear_container()
        
        # Header halaman
        page_title = tk.Label(
            self.container,
            text="🛒 HALAMAN PEMESANAN",
            font=("Arial", 20, "bold"),
            bg=self.colors["baby_blue"],
            fg=self.colors["ocean_blue"],
            pady=10
        )
        page_title.pack()
        
        # Frame utama dengan dua kolom
        main_frame = tk.Frame(self.container, bg=self.colors["baby_blue"])
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Kolom kiri: Form nomor meja dan pesanan
        left_frame = tk.Frame(main_frame, bg=self.colors["white"], 
                             highlightbackground=self.colors["medium_blue"],
                             highlightthickness=2, borderwidth=5, relief="ridge",
                             width=420)
        left_frame.pack(side="left", fill="both", padx=(0, 10))
        left_frame.pack_propagate(False)
        
        # Pemilihan nomor meja
        table_frame = tk.Frame(left_frame, bg=self.colors["white"], pady=15, padx=20)
        table_frame.pack(fill="x")
        
        table_label = tk.Label(
            table_frame,
            text="Nomor Meja:",
            font=("Arial", 14, "bold"),
            bg=self.colors["white"],
            fg=self.colors["ocean_blue"]
        )
        table_label.pack(anchor="w")
        
        table_options = [str(i) for i in range(1, 21)]
        table_combo = ttk.Combobox(
            table_frame,
            textvariable=self.table_number,
            values=table_options,
            state="readonly",
            font=("Arial", 12),
            width=10
        )
        table_combo.pack(pady=5, anchor="w")
        
        # Daftar pesanan
        order_label = tk.Label(
            table_frame,
            text="Pesanan Anda:",
            font=("Arial", 14, "bold"),
            bg=self.colors["white"],
            fg=self.colors["ocean_blue"],
            pady=10
        )
        order_label.pack(anchor="w")
        
        # Canvas untuk scrolling pesanan
        order_canvas = tk.Canvas(table_frame, bg=self.colors["baby_blue"], 
                                height=300, highlightbackground=self.colors["sky_blue"],
                                highlightthickness=1)
        order_scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=order_canvas.yview)
        order_list_frame = tk.Frame(order_canvas, bg=self.colors["baby_blue"])
        
        order_list_frame.bind(
            "<Configure>",
            lambda e: order_canvas.configure(scrollregion=order_canvas.bbox("all"))
        )
        
        order_canvas.create_window((0, 0), window=order_list_frame, anchor="nw")
        order_canvas.configure(yscrollcommand=order_scrollbar.set)
        
        order_canvas.pack(side="left", fill="both", expand=True)
        order_scrollbar.pack(side="right", fill="y")
        
        # Tampilkan pesanan saat ini
        self.display_current_order(order_list_frame)
        
        # Total harga
        total_frame = tk.Frame(left_frame, bg=self.colors["sand"], 
                              highlightbackground=self.colors["ocean_blue"],
                              highlightthickness=1, padx=20, pady=15)
        total_frame.pack(fill="x", padx=20, pady=15)
        
        total_label = tk.Label(
            total_frame,
            text="Total Pesanan:",
            font=("Arial", 14, "bold"),
            bg=self.colors["sand"],
            fg=self.colors["ocean_blue"]
        )
        total_label.pack(anchor="w")
        
        self.total_price_label = tk.Label(
            total_frame,
            text=self.calculate_total(),
            font=("Arial", 18, "bold"),
            bg=self.colors["sand"],
            fg=self.colors["coral"]
        )
        self.total_price_label.pack(anchor="w", pady=5)
        
        # Tombol aksi
        btn_frame = tk.Frame(left_frame, bg=self.colors["white"], pady=15)
        btn_frame.pack(fill="x")
        
        cancel_btn = tk.Button(
            btn_frame,
            text="❌ BATALKAN PESANAN",
            font=("Arial", 12, "bold"),
            bg=self.colors["coral"],
            fg=self.colors["white"],
            cursor="hand2",
            command=self.cancel_order,
            padx=15,
            pady=8,
            width=20
        )
        cancel_btn.pack(pady=5)
        
        submit_btn = tk.Button(
            btn_frame,
            text="✅ KIRIM PESANAN",
            font=("Arial", 12, "bold"),
            bg=self.colors["seaweed"],
            fg=self.colors["white"],
            cursor="hand2",
            command=self.submit_order,
            padx=15,
            pady=8,
            width=20
        )
        submit_btn.pack(pady=5)
        
        # Kolom kanan: Ringkasan pesanan
        right_frame = tk.Frame(main_frame, bg=self.colors["white"], 
                              highlightbackground=self.colors["medium_blue"],
                              highlightthickness=2, borderwidth=5, relief="ridge",
                              width=420)
        right_frame.pack(side="right", fill="both")
        right_frame.pack_propagate(False)
        
        summary_title = tk.Label(
            right_frame,
            text="📝 RINGKASAN PESANAN",
            font=("Arial", 16, "bold"),
            bg=self.colors["sand"],
            fg=self.colors["ocean_blue"],
            pady=12
        )
        summary_title.pack(fill="x")
        
        summary_frame = tk.Frame(right_frame, bg=self.colors["white"], padx=20, pady=20)
        summary_frame.pack(fill="both", expand=True)
        
        # Tampilkan ringkasan pesanan
        self.display_order_summary(summary_frame)
        
        # Tombol kembali
        back_btn = tk.Button(
            self.container,
            text="← Kembali ke Beranda",
            font=("Arial", 12, "bold"),
            bg=self.colors["ocean_blue"],
            fg=self.colors["white"],
            cursor="hand2",
            command=self.show_home_page,
            padx=15,
            pady=8
        )
        back_btn.pack(pady=10)
    
    def display_current_order(self, parent_frame):
        """Tampilkan pesanan saat ini"""
        # Hapus item lama
        for widget in parent_frame.winfo_children():
            widget.destroy()
        
        if not self.current_order:
            empty_label = tk.Label(
                parent_frame,
                text="Belum ada pesanan\n\nKlik 'Tambah' pada menu untuk memesan",
                font=("Arial", 12),
                bg=self.colors["baby_blue"],
                fg=self.colors["ocean_blue"],
                pady=30
            )
            empty_label.pack()
            return
        
        # Tampilkan setiap item pesanan
        for idx, item in enumerate(self.current_order):
            item_frame = tk.Frame(parent_frame, bg=self.colors["white"], 
                                 highlightbackground=self.colors["sky_blue"],
                                 highlightthickness=1, padx=10, pady=8, 
                                 borderwidth=2, relief="ridge")
            item_frame.pack(fill="x", pady=5)
            
            # Nama item dan quantity
            item_info = tk.Frame(item_frame, bg=self.colors["white"])
            item_info.pack(fill="x")
            
            name_label = tk.Label(
                item_info,
                text=f"{item['name']} (x{item['quantity']})",
                font=("Arial", 12, "bold"),
                bg=self.colors["white"],
                fg=self.colors["deep_blue"],
                anchor="w"
            )
            name_label.pack(side="left")
            
            price_label = tk.Label(
                item_info,
                text=f"Rp {item['price'] * item['quantity']:,}",
                font=("Arial", 12, "bold"),
                bg=self.colors["white"],
                fg=self.colors["coral"],
                anchor="e"
            )
            price_label.pack(side="right")
            
            # Tombol hapus
            remove_btn = tk.Button(
                item_frame,
                text="✕ Hapus",
                font=("Arial", 9, "bold"),
                bg="#ffcccb",
                fg="#c62828",
                cursor="hand2",
                command=lambda i=idx: self.remove_from_order(i),
                padx=5,
                pady=2
            )
            remove_btn.pack(side="right", pady=(5, 0))
    
    def display_order_summary(self, parent_frame):
        """Tampilkan ringkasan pesanan di kolom kanan"""
        # Hapus item lama
        for widget in parent_frame.winfo_children():
            widget.destroy()
        
        if not self.current_order:
            empty_label = tk.Label(
                parent_frame,
                text="Belum ada pesanan\n\nSilakan tambahkan item dari menu",
                font=("Arial", 12),
                bg=self.colors["white"],
                fg=self.colors["ocean_blue"],
                pady=40,
                justify="center"
            )
            empty_label.pack(fill="both", expand=True)
            return
        
        # Informasi meja
        table_info = tk.Label(
            parent_frame,
            text=f"Meja Nomor: {self.table_number.get()}",
            font=("Arial", 13, "bold"),
            bg=self.colors["white"],
            fg=self.colors["ocean_blue"],
            pady=5
        )
        table_info.pack(anchor="w", pady=(0, 15))
        
        # Daftar item
        for item in self.current_order:
            item_frame = tk.Frame(parent_frame, bg=self.colors["white"], pady=5)
            item_frame.pack(fill="x", side="top")
            
            item_name = tk.Label(
                item_frame,
                text=f"{item['name']} x{item['quantity']}",
                font=("Arial", 11),
                bg=self.colors["white"],
                fg=self.colors["deep_blue"],
                anchor="w"
            )
            item_name.pack(side="left", fill="x", expand=True)
            
            item_price = tk.Label(
                item_frame,
                text=f"Rp {item['price'] * item['quantity']:,}",
                font=("Arial", 11, "bold"),
                bg=self.colors["white"],
                fg=self.colors["coral"],
                anchor="e"
            )
            item_price.pack(side="right")
        
        # Garis pemisah
        separator = tk.Frame(parent_frame, bg=self.colors["sky_blue"], height=2)
        separator.pack(fill="x", pady=15)
        
        # Total
        total_label = tk.Label(
            parent_frame,
            text="TOTAL:",
            font=("Arial", 14, "bold"),
            bg=self.colors["white"],
            fg=self.colors["ocean_blue"]
        )
        total_label.pack(anchor="w", pady=(10, 5))
        
        total_value = tk.Label(
            parent_frame,
            text=self.calculate_total(),
            font=("Arial", 18, "bold"),
            bg=self.colors["white"],
            fg=self.colors["coral"]
        )
        total_value.pack(anchor="w")
        
        # Catatan
        note_label = tk.Label(
            parent_frame,
            text="* Pesanan akan dikirim ke dapur setelah dikonfirmasi",
            font=("Arial", 9, "italic"),
            bg=self.colors["white"],
            fg=self.colors["deep_blue"],
            pady=20
        )
        note_label.pack(anchor="w")
    
    def calculate_total(self):
        """Hitung total harga pesanan"""
        total = sum(item["price"] * item["quantity"] for item in self.current_order)
        return f"Rp {total:,}"
    
    def remove_from_order(self, index):
        """Hapus item dari pesanan"""
        removed_item = self.current_order.pop(index)
        messagebox.showinfo("Dihapus", f"{removed_item['name']} dihapus dari pesanan")
        # Refresh halaman order
        if hasattr(self, 'order_list_frame'):
            self.display_current_order(self.order_list_frame)
        self.total_price_label.config(text=self.calculate_total())
        # Refresh ringkasan
        summary_frame = self.container.winfo_children()[1].winfo_children()[1].winfo_children()[1]
        self.display_order_summary(summary_frame)
    
    def cancel_order(self):
        """Batalkan seluruh pesanan"""
        if messagebox.askyesno("Konfirmasi", "Batalkan seluruh pesanan?"):
            self.current_order = []
            self.table_number.set("1")
            messagebox.showinfo("Dibatalkan", "Pesanan berhasil dibatalkan")
            self.show_order_page()
    
    def submit_order(self):
        """Kirim pesanan ke dapur"""
        if not self.current_order:
            messagebox.showwarning("Peringatan", "Pesanan masih kosong!")
            return
        
        if messagebox.askyesno("Konfirmasi Pesanan", 
                              f"Kirim pesanan untuk Meja {self.table_number.get()}?\n\nTotal: {self.calculate_total()}"):
            # Simpan pesanan ke history
            order_data = {
                "table": self.table_number.get(),
                "items": self.current_order.copy(),
                "total": self.calculate_total(),
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            self.order_history.append(order_data)
            
            # Simpan ke file
            self.save_order_history()
            
            # Reset pesanan
            self.current_order = []
            
            # Tampilkan konfirmasi
            messagebox.showinfo("Berhasil!", 
                              f"Pesanan untuk Meja {order_data['table']} berhasil dikirim!\n\n"
                              f"Total: {order_data['total']}\n"
                              f"Waktu: {order_data['timestamp']}\n\n"
                              "Pesanan akan segera diproses oleh dapur kami.")
            
            # Kembali ke halaman utama
            self.show_home_page()
    
    def show_feedback_page(self):
        """Tampilkan halaman kritik dan saran"""
        self.clear_container()
        
        # Header halaman
        page_title = tk.Label(
            self.container,
            text="💬 KRITIK & SARAN PELANGGAN",
            font=("Arial", 20, "bold"),
            bg=self.colors["baby_blue"],
            fg=self.colors["ocean_blue"],
            pady=10
        )
        page_title.pack()
        
        # Frame konten
        content_frame = tk.Frame(self.container, bg=self.colors["white"], 
                               highlightbackground=self.colors["medium_blue"],
                               highlightthickness=2, borderwidth=5, relief="ridge",
                               padx=30, pady=25)
        content_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Instruksi
        instr_label = tk.Label(
            content_frame,
            text="Kami menghargai masukan Anda untuk meningkatkan pelayanan kami",
            font=("Arial", 13),
            bg=self.colors["white"],
            fg=self.colors["deep_blue"],
            pady=10
        )
        instr_label.pack()
        
        # Nama pelanggan
        name_frame = tk.Frame(content_frame, bg=self.colors["white"], pady=10)
        name_frame.pack(fill="x")
        
        name_label = tk.Label(
            name_frame,
            text="Nama (Opsional):",
            font=("Arial", 12),
            bg=self.colors["white"],
            fg=self.colors["ocean_blue"]
        )
        name_label.pack(anchor="w")
        
        self.feedback_name = tk.Entry(
            name_frame,
            font=("Arial", 12),
            width=40,
            relief="solid",
            borderwidth=1
        )
        self.feedback_name.pack(pady=5, anchor="w")
        
        # Rating
        rating_frame = tk.Frame(content_frame, bg=self.colors["white"], pady=15)
        rating_frame.pack(fill="x")
        
        rating_label = tk.Label(
            rating_frame,
            text="Beri Rating:",
            font=("Arial", 12),
            bg=self.colors["white"],
            fg=self.colors["ocean_blue"]
        )
        rating_label.pack(anchor="w")
        
        self.rating_var = tk.IntVar(value=5)
        rating_stars = tk.Frame(rating_frame, bg=self.colors["white"])
        rating_stars.pack(anchor="w", pady=5)
        
        for i in range(1, 6):
            star_btn = tk.Radiobutton(
                rating_stars,
                text="★",
                variable=self.rating_var,
                value=i,
                font=("Arial", 20),
                bg=self.colors["white"],
                fg=self.colors["gold"],
                selectcolor=self.colors["white"],
                indicatoron=0
            )
            star_btn.pack(side="left", padx=2)
        
        # Kritik & saran
        feedback_label = tk.Label(
            content_frame,
            text="Kritik & Saran:",
            font=("Arial", 12),
            bg=self.colors["white"],
            fg=self.colors["ocean_blue"],
            pady=5
        )
        feedback_label.pack(anchor="w")
        
        self.feedback_text = scrolledtext.ScrolledText(
            content_frame,
            font=("Arial", 11),
            width=60,
            height=10,
            wrap=tk.WORD,
            relief="solid",
            borderwidth=1
        )
        self.feedback_text.pack(pady=5)
        
        # Tombol kirim
        submit_btn = tk.Button(
            content_frame,
            text="KIRIM MASUKAN",
            font=("Arial", 14, "bold"),
            bg=self.colors["seaweed"],
            fg=self.colors["white"],
            cursor="hand2",
            command=self.submit_feedback,
            padx=30,
            pady=10
        )
        submit_btn.pack(pady=15)
        
        # Tombol kembali
        back_btn = tk.Button(
            self.container,
            text="← Kembali ke Beranda",
            font=("Arial", 12, "bold"),
            bg=self.colors["ocean_blue"],
            fg=self.colors["white"],
            cursor="hand2",
            command=self.show_home_page,
            padx=15,
            pady=8
        )
        back_btn.pack(pady=10)
    
    def submit_feedback(self):
        """Kirim kritik dan saran"""
        feedback = self.feedback_text.get("1.0", tk.END).strip()
        name = self.feedback_name.get().strip() or "Pelanggan"
        rating = self.rating_var.get()
        
        if not feedback:
            messagebox.showwarning("Peringatan", "Silakan isi kritik atau saran terlebih dahulu!")
            return
        
        # Simpan feedback ke file
        feedback_data = {
            "name": name,
            "rating": rating,
            "feedback": feedback,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        # Pastikan folder feedbacks ada
        if not os.path.exists("feedbacks"):
            os.makedirs("feedbacks")
        
        # Simpan ke file JSON
        filename = f"feedbacks/feedback_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(filename, "w") as f:
            json.dump(feedback_data, f, indent=4)
        
        messagebox.showinfo("Terima Kasih!", 
                          f"Terima kasih atas masukan Anda, {name}!\n"
                          f"Rating: {'★' * rating}\n\n"
                          "Masukan Anda telah kami terima dan akan menjadi bahan evaluasi kami.")
        
        # Reset form
        self.feedback_name.delete(0, tk.END)
        self.feedback_text.delete("1.0", tk.END)
        self.rating_var.set(5)
    
    def save_order_history(self):
        """Simpan riwayat pesanan ke file"""
        if not os.path.exists("orders"):
            os.makedirs("orders")
        
        filename = f"orders/order_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(filename, "w") as f:
            json.dump(self.order_history[-1], f, indent=4)
    
    def load_order_history(self):
        """Muat riwayat pesanan dari file"""
        if os.path.exists("orders"):
            # Untuk demo, kita tidak benar-benar memuat semua history
            # Di implementasi nyata, kita bisa memuat dari file-file JSON
            pass

if __name__ == "__main__":
    root = tk.Tk()
    
    # Set ikon aplikasi (opsional)
    try:
        # Membuat ikon sederhana jika tidak ada file eksternal
        icon_data = """
        iVBORw0KGgoAAAANSUhEUgAAACAAAAAgCAYAAABzenr0AAAACXBIWXMAAAsTAAALEwEAmpwYAAAA
        B3RJTUUH4QsYFjIY0tJqUgAAAAd0RVh0QXV0aG9yAKZ00xgAAAAJcEhZcwAADsMAAA7DAcdvqGQAAA
        BPSURBVHja7VlBCsMgEPxAn8XH9Ck+qYf2WHoopfQQCNoQJZjdxJS0aWnTQmEhh50dZ2Z3YkTknHv
        M OR8iwm7C9xjhnHOIyDnnEBE457DbMMYgIiAiwDmHiOD1er3rYD9gjEFRFAAARKRpGlRV9X8HmqYB
        VVUBAMAYA2MMjDG0bQvGGGzbAlEUXdcBANB1HcIwhGEYIAxDhGEIzjnEcYwoihDHMeI4RhRFiKIIYR
        giCAIEQYAgCOA8D3ieB8/z4HkePM+D67pwXRdBECAIAjiOA8dxYFkWLMsgCAI4jgPXdWGaJkzThGma
        ME0TpmnCMAzoug5d16FpGjRNgyiKUBQFRVGgKAryPEee58iyDJqmQdM0KIqCNE2RpinSNEWapkiSBE
        kSQNd16LoOTdOgqipUVYWiKFAUBbIsQ5ZlSJIESZIgjmPEcYwoihBFEcIwRBiG8H0fvu/D8zx4ngfXd
        eE4DhzHgW3bsG0blmXBMExomgbTNKFrGnRVhaZqUFUViqJAVhTIsow8z5HnObIsQ5qmyNIUSZIgjmM
        kSYI4jhHHMaIoQhiGCIMQfhDA9wP4XgDP8+B5HlzXhet6cF0XjuPAcRw4tg3btmFZFkzThGEY0HUNu
        qZB1zRomgZVUaEoCmRZhizLkGUZ0jxHnufI8xx5niPPc2RZhizLkGUZkiRBkiSI4xhxHCOKIoRhiCAI4
        Ps+PM+D53lwXReu68JxHNi2Ddu2YVkWTNOEYRjQdR26rkPTNGiaBlVVoaoqFEWBqqpQVRWapkHXdei6
        DtM0YZomLMuCbduw bRuO48BxHLiuC9d14bouPMeD53nwPA+e58FzPbieC9d14TgOHNuBbduwLAumacIw
        DOi6Dl3XoWkaNE2DqqlQVRWKokCWZciyDFVRoCgKlGWBsixRliXKskRRFCiKAkVRIM9z5HmOLEuRZRnS
        NEWapkiSBEmSII5jxHGMOI4RRRHCMEQQBPB9H77vw/M8uK4L13XhOA5sx4Zt27AsC6ZpwjAM6LoOTdOg
        aRo0TYOqqlBVFZqmQdd1GIZBjDGIMYgxiDGIc45xznHOIc45xjnHOecY5xznnGOcc4xzjnHO8QMASldE
        VvEefKUAAAAASUVORK5CYII="""
        # Tidak akan digunakan karena base64 mungkin tidak valid, tapi untuk demo
        pass
    except:
        pass
    
    app = SeafoodRestaurantApp(root)
    root.mainloop()