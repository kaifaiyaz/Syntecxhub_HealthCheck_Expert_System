import tkinter as tk
from tkinter import ttk, messagebox
import expert_system as es


# ============================================================
# FITAI - COLORFUL FITNESS & NUTRITION DASHBOARD
# ============================================================

class FitnessApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("FitAI - Fitness & Nutrition Assistant")
        self.geometry("1250x820")
        self.minsize(1080, 720)
        self.configure(bg="#0b1020")

        # ---------- COLOR PALETTE ----------
        self.bg = "#0b1020"
        self.sidebar = "#10172a"
        self.card = "#151e33"
        self.card_alt = "#1b2740"
        self.border = "#263654"

        self.white = "#f8fbff"
        self.muted = "#8ea1bd"

        self.blue = "#39bdf8"
        self.purple = "#8b5cf6"
        self.pink = "#f43f8f"
        self.green = "#22c55e"
        self.orange = "#f59e0b"
        self.red = "#ef4444"
        self.cyan = "#22d3ee"

        self.configure_styles()
        self.create_variables()
        self.build_header()
        self.build_profile()
        self.build_dashboard()
        self.build_status()

    # ========================================================
    # STYLE
    # ========================================================

    def configure_styles(self):
        style = ttk.Style(self)

        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure(
            "TCombobox",
            fieldbackground=self.card_alt,
            background=self.card_alt,
            foreground=self.white,
            arrowcolor=self.blue,
            bordercolor=self.border,
            lightcolor=self.card_alt,
            darkcolor=self.card_alt,
            padding=7
        )

        style.map(
            "TCombobox",
            fieldbackground=[("readonly", self.card_alt)],
            foreground=[("readonly", self.white)]
        )

        style.configure(
            "Analyze.TButton",
            background=self.blue,
            foreground="#06101e",
            font=("Segoe UI", 10, "bold"),
            padding=(18, 10),
            borderwidth=0
        )

        style.map(
            "Analyze.TButton",
            background=[("active", "#7dd3fc")]
        )

        style.configure(
            "Secondary.TButton",
            background=self.card_alt,
            foreground=self.white,
            font=("Segoe UI", 10, "bold"),
            padding=(15, 9),
            borderwidth=0
        )

        style.map(
            "Secondary.TButton",
            background=[("active", "#273858")]
        )

    # ========================================================
    # VARIABLES
    # ========================================================

    def create_variables(self):
        self.age_var = tk.StringVar(value="22")
        self.gender_var = tk.StringVar(value="Male")
        self.height_var = tk.StringVar(value="178")
        self.weight_var = tk.StringVar(value="66")

        self.activity_var = tk.StringVar(value="Active")
        self.goal_var = tk.StringVar(value="Muscle Gain")
        self.experience_var = tk.StringVar(value="Intermediate")
        self.environment_var = tk.StringVar(value="Gym")
        self.days_var = tk.StringVar(value="6")

        self.status_var = tk.StringVar(
            value="Ready — enter your profile and analyze."
        )

        self.metrics = {}

    # ========================================================
    # HEADER
    # ========================================================

    def build_header(self):
        top = tk.Frame(self, bg=self.bg)
        top.pack(fill="x", padx=28, pady=(22, 10))

        # Brand
        brand = tk.Frame(top, bg=self.bg)
        brand.pack(side="left")

        logo = tk.Canvas(
            brand,
            width=48,
            height=48,
            bg=self.bg,
            highlightthickness=0
        )
        logo.pack(side="left", padx=(0, 12))

        logo.create_oval(
            4, 4, 44, 44,
            fill=self.purple,
            outline=""
        )
        logo.create_oval(
            13, 13, 35, 35,
            fill=self.blue,
            outline=""
        )

        title_box = tk.Frame(brand, bg=self.bg)
        title_box.pack(side="left")

        tk.Label(
            title_box,
            text="FITAI",
            bg=self.bg,
            fg=self.white,
            font=("Segoe UI", 22, "bold")
        ).pack(anchor="w")

        tk.Label(
            title_box,
            text="AI FITNESS & NUTRITION ASSISTANT",
            bg=self.bg,
            fg=self.muted,
            font=("Segoe UI", 9, "bold")
        ).pack(anchor="w")

        # Right badge
        badge = tk.Frame(
            top,
            bg="#17213a",
            highlightbackground=self.border,
            highlightthickness=1
        )
        badge.pack(side="right", pady=5)

        tk.Label(
            badge,
            text="● AI ENGINE ONLINE",
            bg="#17213a",
            fg=self.green,
            font=("Segoe UI", 9, "bold"),
            padx=14,
            pady=8
        ).pack()

    # ========================================================
    # PROFILE
    # ========================================================

    def build_profile(self):
        wrapper = tk.Frame(
            self,
            bg=self.card,
            highlightbackground=self.border,
            highlightthickness=1
        )
        wrapper.pack(fill="x", padx=28, pady=(4, 14))

        heading = tk.Frame(wrapper, bg=self.card)
        heading.pack(fill="x", padx=20, pady=(15, 6))

        tk.Label(
            heading,
            text="PERSONAL PROFILE",
            bg=self.card,
            fg=self.white,
            font=("Segoe UI", 12, "bold")
        ).pack(side="left")

        tk.Label(
            heading,
            text="Tell FitAI about yourself",
            bg=self.card,
            fg=self.muted,
            font=("Segoe UI", 9)
        ).pack(side="left", padx=14)

        fields = tk.Frame(wrapper, bg=self.card)
        fields.pack(fill="x", padx=18, pady=(0, 8))

        self.field(fields, "Age", self.age_var, 0, 0)
        self.combo(fields, "Gender", self.gender_var,
                   ["Male", "Female"], 0, 1)
        self.field(fields, "Height (cm)", self.height_var, 0, 2)
        self.field(fields, "Weight (kg)", self.weight_var, 0, 3)

        self.combo(
            fields,
            "Activity",
            self.activity_var,
            ["Sedentary", "Light", "Moderate", "Active", "Very Active"],
            1, 0
        )

        self.combo(
            fields,
            "Goal",
            self.goal_var,
            ["Muscle Gain", "Weight Loss", "Maintenance"],
            1, 1
        )

        self.combo(
            fields,
            "Experience",
            self.experience_var,
            ["Beginner", "Intermediate"],
            1, 2
        )

        self.combo(
            fields,
            "Environment",
            self.environment_var,
            ["Gym", "Home Workout"],
            1, 3
        )

        self.field(
            fields,
            "Training Days / Week",
            self.days_var,
            2, 0
        )

        actions = tk.Frame(wrapper, bg=self.card)
        actions.pack(fill="x", padx=20, pady=(5, 16))

        tk.Button(
            actions,
            text="CLEAR",
            command=self.clear_form,
            bg=self.card_alt,
            fg=self.white,
            activebackground="#2b3a5a",
            activeforeground=self.white,
            relief="flat",
            bd=0,
            font=("Segoe UI", 9, "bold"),
            padx=18,
            pady=9,
            cursor="hand2"
        ).pack(side="right", padx=(8, 0))

        tk.Button(
            actions,
            text="ANALYZE MY PROFILE  →",
            command=self.analyze,
            bg=self.blue,
            fg="#06101e",
            activebackground="#7dd3fc",
            activeforeground="#06101e",
            relief="flat",
            bd=0,
            font=("Segoe UI", 10, "bold"),
            padx=20,
            pady=9,
            cursor="hand2"
        ).pack(side="right")

        for i in range(4):
            fields.columnconfigure(i, weight=1)

    def field(self, parent, label, variable, row, column):
        box = tk.Frame(parent, bg=self.card)
        box.grid(
            row=row,
            column=column,
            sticky="ew",
            padx=5,
            pady=5
        )

        tk.Label(
            box,
            text=label.upper(),
            bg=self.card,
            fg=self.muted,
            font=("Segoe UI", 8, "bold")
        ).pack(anchor="w")

        entry = tk.Entry(
            box,
            textvariable=variable,
            bg=self.card_alt,
            fg=self.white,
            insertbackground=self.blue,
            relief="flat",
            bd=0,
            font=("Segoe UI", 10)
        )
        entry.pack(fill="x", pady=(4, 0), ipady=7)

    def combo(self, parent, label, variable, values, row, column):
        box = tk.Frame(parent, bg=self.card)
        box.grid(
            row=row,
            column=column,
            sticky="ew",
            padx=5,
            pady=5
        )

        tk.Label(
            box,
            text=label.upper(),
            bg=self.card,
            fg=self.muted,
            font=("Segoe UI", 8, "bold")
        ).pack(anchor="w")

        combo = ttk.Combobox(
            box,
            textvariable=variable,
            values=values,
            state="readonly",
            font=("Segoe UI", 10)
        )
        combo.pack(fill="x", pady=(4, 0), ipady=3)

    # ========================================================
    # MAIN DASHBOARD
    # ========================================================

    def build_dashboard(self):
        area = tk.Frame(self, bg=self.bg)
        area.pack(fill="both", expand=True, padx=28, pady=(0, 10))

        # Scrollable canvas
        canvas = tk.Canvas(
            area,
            bg=self.bg,
            highlightthickness=0
        )
        scrollbar = ttk.Scrollbar(
            area,
            orient="vertical",
            command=canvas.yview
        )

        self.dashboard_frame = tk.Frame(
            canvas,
            bg=self.bg
        )

        window_id = canvas.create_window(
            (0, 0),
            window=self.dashboard_frame,
            anchor="nw"
        )

        def resize(event):
            canvas.itemconfig(
                window_id,
                width=event.width
            )

        canvas.bind("<Configure>", resize)

        self.dashboard_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(
                scrollregion=canvas.bbox("all")
            )
        )

        canvas.configure(
            yscrollcommand=scrollbar.set
        )

        canvas.pack(
            side="left",
            fill="both",
            expand=True
        )
        scrollbar.pack(
            side="right",
            fill="y"
        )

        # Enable mouse-wheel scrolling anywhere over the dashboard.
        def on_mousewheel(event):
            # Windows / macOS
            if event.delta:
                canvas.yview_scroll(
                    int(-1 * (event.delta / 120)),
                    "units"
                )

        def on_linux_scroll_up(event):
            canvas.yview_scroll(-3, "units")

        def on_linux_scroll_down(event):
            canvas.yview_scroll(3, "units")

        canvas.bind("<MouseWheel>", on_mousewheel)
        self.dashboard_frame.bind("<MouseWheel>", on_mousewheel)

        canvas.bind("<Button-4>", on_linux_scroll_up)
        canvas.bind("<Button-5>", on_linux_scroll_down)
        self.dashboard_frame.bind("<Button-4>", on_linux_scroll_up)
        self.dashboard_frame.bind("<Button-5>", on_linux_scroll_down)

        # Keyboard scrolling.
        canvas.bind(
            "<Prior>",
            lambda event: canvas.yview_scroll(-8, "units")
        )
        canvas.bind(
            "<Next>",
            lambda event: canvas.yview_scroll(8, "units")
        )
        canvas.bind(
            "<Home>",
            lambda event: canvas.yview_moveto(0)
        )
        canvas.bind(
            "<End>",
            lambda event: canvas.yview_moveto(1)
        )

        self.build_welcome()
        self.build_metric_cards()
        self.build_progress_section()
        self.build_weekly_section()
        self.build_badges_section()
        self.build_tabs()

    def build_welcome(self):
        box = tk.Frame(
            self.dashboard_frame,
            bg=self.bg
        )
        box.pack(fill="x", pady=(0, 12))

        tk.Label(
            box,
            text="Your fitness. Your data. Your plan.",
            bg=self.bg,
            fg=self.white,
            font=("Segoe UI", 18, "bold")
        ).pack(anchor="w")

        tk.Label(
            box,
            text="AI-powered recommendations based on your personal profile.",
            bg=self.bg,
            fg=self.muted,
            font=("Segoe UI", 10)
        ).pack(anchor="w", pady=(2, 0))

    # ========================================================
    # METRIC CARDS
    # ========================================================

    def build_metric_cards(self):
        row = tk.Frame(
            self.dashboard_frame,
            bg=self.bg
        )
        row.pack(fill="x", pady=(0, 14))

        data = [
            ("BMI", "bmi", self.blue, "Body Mass Index"),
            ("BMR", "bmr", self.purple, "Basal Metabolic Rate"),
            ("TDEE", "tdee", self.cyan, "Daily Energy Need"),
            ("TARGET", "target", self.orange, "Goal Calories"),
            ("PROTEIN", "protein", self.green, "Daily Protein"),
            ("SCORE", "score", self.pink, "Profile Score")
        ]

        for title, key, color, subtitle in data:
            card = tk.Frame(
                row,
                bg=self.card,
                highlightbackground=self.border,
                highlightthickness=1
            )
            card.pack(
                side="left",
                fill="both",
                expand=True,
                padx=4
            )

            stripe = tk.Frame(
                card,
                bg=color,
                height=4
            )
            stripe.pack(fill="x")

            tk.Label(
                card,
                text=title,
                bg=self.card,
                fg=self.muted,
                font=("Segoe UI", 8, "bold")
            ).pack(anchor="w", padx=14, pady=(12, 2))

            value = tk.Label(
                card,
                text="--",
                bg=self.card,
                fg=color,
                font=("Segoe UI", 18, "bold")
            )
            value.pack(anchor="w", padx=14)

            tk.Label(
                card,
                text=subtitle,
                bg=self.card,
                fg="#6f829e",
                font=("Segoe UI", 8)
            ).pack(anchor="w", padx=14, pady=(1, 12))

            self.metrics[key] = value

    # ========================================================
    # PROGRESS / SCORE
    # ========================================================

    def build_progress_section(self):
        row = tk.Frame(
            self.dashboard_frame,
            bg=self.bg
        )
        row.pack(fill="x", pady=(0, 14))

        # Score card
        score_card = tk.Frame(
            row,
            bg=self.card,
            highlightbackground=self.border,
            highlightthickness=1
        )
        score_card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(4, 7)
        )

        tk.Label(
            score_card,
            text="FITNESS PROFILE",
            bg=self.card,
            fg=self.white,
            font=("Segoe UI", 12, "bold")
        ).pack(anchor="w", padx=18, pady=(16, 0))

        tk.Label(
            score_card,
            text="Your overall project score",
            bg=self.card,
            fg=self.muted,
            font=("Segoe UI", 9)
        ).pack(anchor="w", padx=18)

        self.score_canvas = tk.Canvas(
            score_card,
            width=190,
            height=145,
            bg=self.card,
            highlightthickness=0
        )
        self.score_canvas.pack(pady=4)

        self.score_canvas.create_oval(
            28, 5, 162, 139,
            outline="#263654",
            width=13
        )

        self.score_arc = self.score_canvas.create_arc(
            28, 5, 162, 139,
            start=90,
            extent=0,
            outline=self.pink,
            width=13,
            style="arc"
        )

        self.score_text = self.score_canvas.create_text(
            95, 67,
            text="--",
            fill=self.white,
            font=("Segoe UI", 22, "bold")
        )

        self.score_level = self.score_canvas.create_text(
            95, 97,
            text="Waiting",
            fill=self.muted,
            font=("Segoe UI", 9, "bold")
        )

        # Insight card
        insight_card = tk.Frame(
            row,
            bg=self.card,
            highlightbackground=self.border,
            highlightthickness=1
        )
        insight_card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(7, 4)
        )

        tk.Label(
            insight_card,
            text="PERSONALIZED INSIGHT",
            bg=self.card,
            fg=self.white,
            font=("Segoe UI", 12, "bold")
        ).pack(anchor="w", padx=18, pady=(16, 0))

        tk.Label(
            insight_card,
            text="Generated by the rule-based AI engine",
            bg=self.card,
            fg=self.muted,
            font=("Segoe UI", 9)
        ).pack(anchor="w", padx=18)

        self.insight = tk.Text(
            insight_card,
            height=8,
            bg=self.card_alt,
            fg=self.white,
            relief="flat",
            bd=0,
            wrap="word",
            font=("Segoe UI", 9),
            padx=14,
            pady=12
        )
        self.insight.pack(
            fill="both",
            expand=True,
            padx=16,
            pady=12
        )
        self.insight.insert(
            "1.0",
            "Run your profile analysis to generate personalized insights."
        )
        self.insight.configure(state="disabled")

    # ========================================================
    # WEEKLY PROGRESS
    # ========================================================

    def build_weekly_section(self):
        section = tk.Frame(
            self.dashboard_frame,
            bg=self.card,
            highlightbackground=self.border,
            highlightthickness=1
        )
        section.pack(fill="x", pady=(0, 14))

        header = tk.Frame(section, bg=self.card)
        header.pack(fill="x", padx=18, pady=(16, 4))

        tk.Label(
            header,
            text="WEEKLY ACTIVITY",
            bg=self.card,
            fg=self.white,
            font=("Segoe UI", 12, "bold")
        ).pack(side="left")

        tk.Label(
            header,
            text="Training consistency",
            bg=self.card,
            fg=self.muted,
            font=("Segoe UI", 9)
        ).pack(side="left", padx=12)

        self.weekly_value = tk.Label(
            header,
            text="0 / 7 days",
            bg=self.card,
            fg=self.blue,
            font=("Segoe UI", 9, "bold")
        )
        self.weekly_value.pack(side="right")

        self.weekly_canvas = tk.Canvas(
            section,
            height=155,
            bg=self.card,
            highlightthickness=0
        )
        self.weekly_canvas.pack(
            fill="x",
            padx=16,
            pady=(4, 16)
        )

        self.draw_weekly_chart(0)

    def draw_weekly_chart(self, training_days):
        canvas = self.weekly_canvas
        canvas.delete("all")

        width = max(canvas.winfo_width(), 760)
        height = 155

        days = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]

        # Demo visualization based on the selected weekly frequency.
        # This is deliberately labeled as a plan/target visualization,
        # not a claim about real completed workouts.
        active_count = max(0, min(training_days, 7))
        heights = [0] * 7

        if active_count:
            for i in range(active_count):
                heights[i] = 70 + (i % 3) * 18

        left = 42
        right = width - 20
        top = 18
        bottom = 112

        canvas.create_line(
            left, bottom, right, bottom,
            fill=self.border,
            width=1
        )

        gap = (right - left) / 7
        bar_width = min(48, gap * 0.52)

        for i, day in enumerate(days):
            center = left + gap * i + gap / 2
            value = heights[i]

            # Background track
            canvas.create_rounded_rect = getattr(
                canvas, "create_rounded_rect", None
            )

            canvas.create_rectangle(
                center - bar_width / 2,
                top,
                center + bar_width / 2,
                bottom,
                fill="#111a2c",
                outline=""
            )

            if value > 0:
                color = (
                    self.blue if i < 3
                    else self.purple if i < 5
                    else self.pink
                )

                canvas.create_rectangle(
                    center - bar_width / 2,
                    bottom - value,
                    center + bar_width / 2,
                    bottom,
                    fill=color,
                    outline=""
                )

                canvas.create_text(
                    center,
                    bottom - value - 9,
                    text="●",
                    fill=color,
                    font=("Segoe UI", 8, "bold")
                )

            canvas.create_text(
                center,
                bottom + 22,
                text=day,
                fill=self.muted,
                font=("Segoe UI", 8, "bold")
            )

        canvas.create_text(
            left,
            8,
            anchor="w",
            text="PLANNED TRAINING FREQUENCY",
            fill="#607493",
            font=("Segoe UI", 7, "bold")
        )

    def update_weekly_progress(
        self,
        training_days,
        score,
        activity
    ):
        self.weekly_value.configure(
            text=f"{training_days} / 7 days planned"
        )
        self.draw_weekly_chart(training_days)

    # ========================================================
    # ACHIEVEMENT BADGES
    # ========================================================

    def build_badges_section(self):
        section = tk.Frame(
            self.dashboard_frame,
            bg=self.card,
            highlightbackground=self.border,
            highlightthickness=1
        )
        section.pack(fill="x", pady=(0, 14))

        header = tk.Frame(section, bg=self.card)
        header.pack(fill="x", padx=18, pady=(16, 5))

        tk.Label(
            header,
            text="ACHIEVEMENT BADGES",
            bg=self.card,
            fg=self.white,
            font=("Segoe UI", 12, "bold")
        ).pack(side="left")

        tk.Label(
            header,
            text="Profile milestones",
            bg=self.card,
            fg=self.muted,
            font=("Segoe UI", 9)
        ).pack(side="left", padx=12)

        self.badge_count = tk.Label(
            header,
            text="0 / 4 unlocked",
            bg="#24152a",
            fg=self.pink,
            font=("Segoe UI", 8, "bold"),
            padx=10,
            pady=5
        )
        self.badge_count.pack(side="right")

        self.badges_frame = tk.Frame(
            section,
            bg=self.card
        )
        self.badges_frame.pack(
            fill="x",
            padx=14,
            pady=(4, 18)
        )

        self.badge_widgets = {}

        badge_data = [
            (
                "CONSISTENCY",
                "Train 4+ days",
                self.blue
            ),
            (
                "IRON ROUTINE",
                "Train 6+ days",
                self.purple
            ),
            (
                "GOAL FOCUSED",
                "Score 85+",
                self.green
            ),
            (
                "AI PROFILE",
                "Complete analysis",
                self.pink
            )
        ]

        for index, (name, description, color) in enumerate(
            badge_data
        ):
            card = tk.Frame(
                self.badges_frame,
                bg="#101827",
                highlightbackground=self.border,
                highlightthickness=1
            )
            card.grid(
                row=0,
                column=index,
                sticky="ew",
                padx=4
            )

            icon = tk.Canvas(
                card,
                width=58,
                height=58,
                bg="#101827",
                highlightthickness=0
            )
            icon.pack(pady=(12, 4))

            icon.create_oval(
                8, 8, 50, 50,
                fill=color,
                outline=""
            )
            icon.create_text(
                29, 29,
                text="★",
                fill="#ffffff",
                font=("Segoe UI", 16, "bold")
            )

            title = tk.Label(
                card,
                text=name,
                bg="#101827",
                fg=self.muted,
                font=("Segoe UI", 8, "bold")
            )
            title.pack()

            desc = tk.Label(
                card,
                text=description,
                bg="#101827",
                fg="#627492",
                font=("Segoe UI", 8)
            )
            desc.pack(pady=(2, 12))

            self.badge_widgets[name] = {
                "card": card,
                "icon": icon,
                "title": title,
                "desc": desc,
                "color": color
            }

            self.badges_frame.columnconfigure(
                index,
                weight=1
            )

    def update_badges(
        self,
        score,
        training_days,
        goal,
        activity
    ):
        unlocked = 0

        rules = {
            "CONSISTENCY": training_days >= 4,
            "IRON ROUTINE": training_days >= 6,
            "GOAL FOCUSED": score >= 85,
            "AI PROFILE": True
        }

        for name, widgets in self.badge_widgets.items():
            is_unlocked = rules[name]

            if is_unlocked:
                unlocked += 1
                bg = "#17263b"
                fg = widgets["color"]
                subtitle = widgets["desc"].cget("text")
            else:
                bg = "#101827"
                fg = "#42516a"
                subtitle = "Locked"

            widgets["card"].configure(
                bg=bg
            )

            widgets["icon"].configure(
                bg=bg
            )

            widgets["title"].configure(
                bg=bg,
                fg=fg
            )

            widgets["desc"].configure(
                bg=bg,
                fg=fg if is_unlocked else "#4b5b73",
                text=subtitle
            )

            widgets["icon"].delete("all")
            widgets["icon"].create_oval(
                8, 8, 50, 50,
                fill=widgets["color"] if is_unlocked else "#263248",
                outline=""
            )
            widgets["icon"].create_text(
                29, 29,
                text="★" if is_unlocked else "•",
                fill="#ffffff" if is_unlocked else "#687892",
                font=("Segoe UI", 16, "bold")
            )

        self.badge_count.configure(
            text=f"{unlocked} / 4 unlocked"
        )

    # ========================================================
    # TABS
    # ========================================================

    def build_tabs(self):
        tabs = tk.Frame(
            self.dashboard_frame,
            bg=self.card,
            highlightbackground=self.border,
            highlightthickness=1
        )
        tabs.pack(fill="both", expand=True, pady=(0, 20))

        nav = tk.Frame(
            tabs,
            bg=self.card_alt
        )
        nav.pack(fill="x")

        self.tab_buttons = {}
        self.tab_frames = {}

        names = [
            ("Nutrition", self.green),
            ("Workout", self.blue),
            ("Food Guide", self.orange),
            ("AI Reasoning", self.purple)
        ]

        for name, color in names:
            button = tk.Button(
                nav,
                text=name,
                command=lambda n=name: self.select_tab(n),
                bg=self.card_alt,
                fg=self.muted,
                activebackground=self.card,
                activeforeground=self.white,
                relief="flat",
                bd=0,
                font=("Segoe UI", 9, "bold"),
                padx=18,
                pady=10,
                cursor="hand2"
            )
            button.pack(side="left")
            self.tab_buttons[name] = (button, color)

        content = tk.Frame(
            tabs,
            bg=self.card
        )
        content.pack(
            fill="both",
            expand=True
        )

        self.tab_frames["Nutrition"] = self.create_result_text(
            content
        )
        self.tab_frames["Workout"] = self.create_result_text(
            content
        )
        self.tab_frames["Food Guide"] = self.create_result_text(
            content
        )
        self.tab_frames["AI Reasoning"] = self.create_result_text(
            content
        )

        self.select_tab("Nutrition")

    def create_result_text(self, parent):
        frame = tk.Frame(
            parent,
            bg=self.card
        )

        text = tk.Text(
            frame,
            bg=self.card,
            fg=self.white,
            insertbackground=self.white,
            selectbackground=self.blue,
            selectforeground="#06101e",
            relief="flat",
            bd=0,
            wrap="word",
            font=("Consolas", 10),
            padx=20,
            pady=18
        )
        text.pack(
            fill="both",
            expand=True
        )

        return frame, text

    def select_tab(self, name):
        for frame in self.tab_frames.values():
            frame[0].pack_forget()

        self.tab_frames[name][0].pack(
            fill="both",
            expand=True
        )

        for tab_name, (button, color) in self.tab_buttons.items():
            if tab_name == name:
                button.configure(
                    bg=color,
                    fg="#07111f"
                )
            else:
                button.configure(
                    bg=self.card_alt,
                    fg=self.muted
                )

    # ========================================================
    # STATUS
    # ========================================================

    def build_status(self):
        status = tk.Frame(
            self,
            bg="#080d1a"
        )
        status.pack(fill="x", side="bottom")

        tk.Label(
            status,
            textvariable=self.status_var,
            bg="#080d1a",
            fg=self.muted,
            anchor="w",
            padx=20,
            pady=7,
            font=("Segoe UI", 8)
        ).pack(side="left")

        tk.Label(
            status,
            text="FITAI • Rule-Based AI",
            bg="#080d1a",
            fg="#50627f",
            padx=20,
            pady=7,
            font=("Segoe UI", 8, "bold")
        ).pack(side="right")

    # ========================================================
    # ANALYZE
    # ========================================================

    def analyze(self):
        try:
            age = int(self.age_var.get())
            height = float(self.height_var.get())
            weight = float(self.weight_var.get())
            days = int(self.days_var.get())

            if not 13 <= age <= 100:
                raise ValueError("Age must be between 13 and 100.")

            if height <= 0:
                raise ValueError("Height must be greater than 0.")

            if weight <= 0:
                raise ValueError("Weight must be greater than 0.")

            if not 1 <= days <= 7:
                raise ValueError(
                    "Training days must be between 1 and 7."
                )

            gender = self.gender_var.get().lower()

            activity = (
                self.activity_var.get()
                .lower()
                .replace(" ", "_")
            )

            goal = (
                self.goal_var.get()
                .lower()
                .replace(" ", "_")
            )

            experience = self.experience_var.get().lower()

            environment = (
                self.environment_var.get()
                .lower()
                .replace(" ", "_")
            )

            bmi = es.calculate_bmi(
                weight,
                height
            )

            category = es.get_bmi_category(bmi)

            bmr = es.calculate_bmr(
                age,
                gender,
                weight,
                height
            )

            tdee = es.calculate_tdee(
                bmr,
                activity
            )

            target = es.calculate_goal_calories(
                tdee,
                goal
            )

            protein = es.calculate_protein(
                weight,
                goal
            )

            protein, carbs, fat = es.calculate_macros(
                target,
                protein
            )

            system = es.ExpertSystem()

            system.add_fact(goal)
            system.add_fact(experience)
            system.add_fact(environment)
            system.add_fact(activity)

            if days == 6:
                system.add_fact("six_days_training")

            system.forward_chain()

            score = es.calculate_fitness_score(
                bmi,
                activity,
                days,
                protein,
                weight,
                goal
            )

            self.update_dashboard(
                bmi,
                category,
                bmr,
                tdee,
                target,
                protein,
                score,
                goal,
                activity,
                days
            )

            self.update_weekly_progress(
                days,
                score,
                activity
            )

            self.update_badges(
                score,
                days,
                goal,
                activity
            )

            self.update_nutrition(
                tdee,
                target,
                protein,
                carbs,
                fat,
                goal
            )

            self.update_workout(
                goal,
                experience,
                environment,
                days
            )

            self.update_food(
                goal,
                target,
                protein
            )

            self.update_reasoning(system)

            self.status_var.set(
                "Analysis complete — your personalized plan is ready."
            )

        except ValueError as error:
            messagebox.showerror(
                "Check Your Input",
                str(error)
            )

        except Exception as error:
            messagebox.showerror(
                "Application Error",
                f"Something went wrong:\n\n{error}"
            )

    # ========================================================
    # UPDATE DASHBOARD
    # ========================================================

    def update_dashboard(
        self,
        bmi,
        category,
        bmr,
        tdee,
        target,
        protein,
        score,
        goal,
        activity,
        days
    ):
        self.metrics["bmi"].configure(
            text=f"{bmi:.2f}"
        )
        self.metrics["bmr"].configure(
            text=f"{bmr:.0f}"
        )
        self.metrics["tdee"].configure(
            text=f"{tdee:.0f}"
        )
        self.metrics["target"].configure(
            text=f"{target:.0f}"
        )
        self.metrics["protein"].configure(
            text=f"{protein:.0f}g"
        )
        self.metrics["score"].configure(
            text=f"{score}/100"
        )

        level = es.get_score_level(score)

        goal_text = goal.replace("_", " ").title()
        activity_text = activity.replace("_", " ").title()

        content = (
            f"GOAL: {goal_text}\n\n"
            f"BMI CATEGORY: {category}\n"
            f"ACTIVITY: {activity_text}\n"
            f"TRAINING: {days} days/week\n"
            f"PROFILE LEVEL: {level}\n\n"
        )

        if score >= 85:
            content += (
                "Strong profile detected. Keep your training, "
                "nutrition and recovery consistent."
            )
        elif score >= 70:
            content += (
                "Good foundation. Consistency and progressive "
                "improvement can raise your profile further."
            )
        else:
            content += (
                "There is room for improvement. Focus on "
                "sustainable training, nutrition and recovery."
            )

        content += (
            "\n\nThis score is an educational project metric, "
            "not a medical or clinical health rating."
        )

        self.set_text(
            self.insight,
            content
        )

        # Circular score
        extent = -(score / 100) * 360

        if score >= 85:
            color = self.green
        elif score >= 70:
            color = self.orange
        else:
            color = self.red

        self.score_canvas.itemconfigure(
            self.score_arc,
            extent=extent,
            outline=color
        )

        self.score_canvas.itemconfigure(
            self.score_text,
            text=f"{score}"
        )

        self.score_canvas.itemconfigure(
            self.score_level,
            text=level.upper(),
            fill=color
        )

    # ========================================================
    # NUTRITION
    # ========================================================

    def update_nutrition(
        self,
        tdee,
        target,
        protein,
        carbs,
        fat,
        goal
    ):
        if goal == "muscle_gain":
            strategy = "MODERATE CALORIE SURPLUS"
        elif goal == "weight_loss":
            strategy = "MODERATE CALORIE DEFICIT"
        else:
            strategy = "CALORIE MAINTENANCE"

        content = (
            "DAILY NUTRITION TARGET\n"
            + "=" * 60
            + "\n\n"
            f"Maintenance Calories : {tdee:.0f} kcal/day\n"
            f"Goal Calories        : {target:.0f} kcal/day\n\n"
            f"Protein              : {protein:.0f} g/day\n"
            f"Carbohydrates        : {carbs:.0f} g/day\n"
            f"Fat                  : {fat:.0f} g/day\n\n"
            f"STRATEGY              : {strategy}\n\n"
            "These values are estimated project calculations."
        )

        self.set_text(
            self.tab_frames["Nutrition"][1],
            content
        )

    # ========================================================
    # WORKOUT
    # ========================================================

    def update_workout(
        self,
        goal,
        experience,
        environment,
        days
    ):
        plan = es.get_workout_plan(
            goal,
            experience,
            environment,
            days
        )

        lines = [
            "PERSONALIZED WORKOUT PLAN",
            "=" * 60,
            "",
            f"Goal         : {goal.replace('_', ' ').title()}",
            f"Experience   : {experience.title()}",
            f"Environment  : {environment.replace('_', ' ').title()}",
            f"Training     : {days} days/week",
            ""
        ]

        for day, exercises in plan:
            lines.append(day)
            lines.append("-" * 42)

            for exercise, sets in exercises:
                lines.append(
                    f"• {exercise:<32} {sets}"
                )

            lines.append("")

        lines.extend([
            "-" * 60,
            "RECOVERY GUIDANCE",
            "-" * 60
        ])

        if days >= 6:
            lines.extend([
                "• Prioritize adequate recovery and sleep.",
                "• Do not make every session maximum effort.",
                "• Include lighter activity when needed."
            ])
        elif days >= 4:
            lines.extend([
                "• Allow recovery between demanding sessions.",
                "• Focus on consistent progression."
            ])
        else:
            lines.extend([
                "• Focus on full-body movements.",
                "• Allow recovery between sessions."
            ])

        self.set_text(
            self.tab_frames["Workout"][1],
            "\n".join(lines)
        )

    # ========================================================
    # FOOD
    # ========================================================

    def update_food(
        self,
        goal,
        target,
        protein
    ):
        foods = es.get_food_recommendations(goal)

        lines = [
            "PERSONALIZED FOOD GUIDE",
            "=" * 60,
            "",
            f"Goal           : {goal.replace('_', ' ').title()}",
            f"Calories       : {target:.0f} kcal/day",
            f"Protein        : {protein:.0f} g/day",
            "",
            "PROTEIN SOURCES",
            "-" * 60
        ]

        lines.extend(
            f"• {food}"
            for food in foods["protein"]
        )

        lines.extend([
            "",
            "CARBOHYDRATE SOURCES",
            "-" * 60
        ])

        lines.extend(
            f"• {food}"
            for food in foods["carbohydrates"]
        )

        lines.extend([
            "",
            "HEALTHY FAT SOURCES",
            "-" * 60
        ])

        lines.extend(
            f"• {food}"
            for food in foods["healthy_fats"]
        )

        lines.extend([
            "",
            "SUGGESTED MEAL STRUCTURE",
            "-" * 60
        ])

        lines.extend(
            f"• {meal}"
            for meal in foods["meal_structure"]
        )

        self.set_text(
            self.tab_frames["Food Guide"][1],
            "\n".join(lines)
        )

    # ========================================================
    # AI REASONING
    # ========================================================

    def update_reasoning(self, system):
        lines = [
            "AI INFERENCE / REASONING LOG",
            "=" * 60,
            ""
        ]

        if not system.inference_log:
            lines.append("No rules were triggered.")
        else:
            for i, step in enumerate(
                system.inference_log,
                start=1
            ):
                lines.append(
                    f"{i}. {step}"
                )

        lines.extend([
            "",
            "FACT BASE",
            "-" * 60
        ])

        for fact in sorted(system.facts):
            lines.append(
                f"• {fact.replace('_', ' ').title()}"
            )

        self.set_text(
            self.tab_frames["AI Reasoning"][1],
            "\n".join(lines)
        )

    # ========================================================
    # HELPERS
    # ========================================================

    @staticmethod
    def set_text(widget, content):
        widget.configure(state="normal")
        widget.delete("1.0", "end")
        widget.insert("1.0", content)
        widget.configure(state="disabled")

    def clear_form(self):
        self.age_var.set("")
        self.gender_var.set("Male")
        self.height_var.set("")
        self.weight_var.set("")
        self.activity_var.set("Active")
        self.goal_var.set("Muscle Gain")
        self.experience_var.set("Intermediate")
        self.environment_var.set("Gym")
        self.days_var.set("")

        for key in self.metrics:
            self.metrics[key].configure(text="--")

        self.score_canvas.itemconfigure(
            self.score_arc,
            extent=0,
            outline=self.pink
        )
        self.score_canvas.itemconfigure(
            self.score_text,
            text="--"
        )
        self.score_canvas.itemconfigure(
            self.score_level,
            text="WAITING",
            fill=self.muted
        )

        self.set_text(
            self.insight,
            "Run your profile analysis to generate personalized insights."
        )

        for name in self.tab_frames:
            self.set_text(
                self.tab_frames[name][1],
                f"{name.upper()} RESULTS\n\nRun an analysis to generate your personalized {name.lower()}."
            )

        self.status_var.set(
            "Ready — enter your profile and analyze."
        )


# ============================================================
# START APPLICATION
# ============================================================

if __name__ == "__main__":
    app = FitnessApp()
    app.mainloop()
