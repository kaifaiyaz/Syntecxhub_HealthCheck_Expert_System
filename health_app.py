import tkinter as tk
from tkinter import ttk, messagebox
from expert_system import ExpertSystem


class HealthCheckApp:
    def __init__(self, root):
        self.root = root
        self.root.title("HealthCheck — Rule-Based Health Expert System")
        self.root.geometry("1200x760")
        self.root.minsize(1050, 700)
        self.root.configure(bg="#0b1220")

        self.setup_style()
        self.build_interface()

    def setup_style(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Health.TNotebook",
            background="#111a2b",
            borderwidth=0
        )

        style.configure(
            "Health.TNotebook.Tab",
            background="#18243a",
            foreground="#9fb0c7",
            padding=(18, 10),
            font=("Segoe UI", 10, "bold"),
            borderwidth=0
        )

        style.map(
            "Health.TNotebook.Tab",
            background=[
                ("selected", "#19a7e8")
            ],
            foreground=[
                ("selected", "#ffffff")
            ]
        )

    def build_interface(self):
        header = tk.Frame(
            self.root,
            bg="#0f172a",
            height=105
        )
        header.pack(fill="x")
        header.pack_propagate(False)

        title_frame = tk.Frame(
            header,
            bg="#0f172a"
        )
        title_frame.pack(
            anchor="w",
            padx=32,
            pady=18
        )

        tk.Label(
            title_frame,
            text="🩺",
            font=("Segoe UI Emoji", 30),
            fg="#38bdf8",
            bg="#0f172a"
        ).pack(
            side="left",
            padx=(0, 12)
        )

        text_frame = tk.Frame(
            title_frame,
            bg="#0f172a"
        )
        text_frame.pack(side="left")

        tk.Label(
            text_frame,
            text="HealthCheck",
            font=("Segoe UI", 27, "bold"),
            fg="#38bdf8",
            bg="#0f172a"
        ).pack(anchor="w")

        tk.Label(
            text_frame,
            text="Rule-Based Health Expert System • Forward Chaining",
            font=("Segoe UI", 10),
            fg="#8fa3bd",
            bg="#0f172a"
        ).pack(anchor="w")

        main = tk.Frame(
            self.root,
            bg="#0b1220"
        )
        main.pack(
            fill="both",
            expand=True,
            padx=22,
            pady=(5, 15)
        )

        main.columnconfigure(0, weight=1)
        main.columnconfigure(1, weight=2)
        main.rowconfigure(0, weight=1)

        self.build_symptom_panel(main)
        self.build_analysis_panel(main)

        footer = tk.Frame(
            self.root,
            bg="#0b1220"
        )
        footer.pack(
            fill="x",
            padx=25,
            pady=(0, 10)
        )

        tk.Label(
            footer,
            text="Educational demonstration only • Not a medical diagnosis or treatment system",
            font=("Segoe UI", 9),
            fg="#64748b",
            bg="#0b1220"
        ).pack()

    def build_symptom_panel(self, parent):
        panel = tk.Frame(
            parent,
            bg="#111a2b",
            highlightbackground="#22304a",
            highlightthickness=1
        )
        panel.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(0, 12)
        )

        tk.Label(
            panel,
            text="SYMPTOM INPUT",
            font=("Segoe UI", 10, "bold"),
            fg="#38bdf8",
            bg="#111a2b"
        ).pack(
            anchor="w",
            padx=24,
            pady=(22, 4)
        )

        tk.Label(
            panel,
            text="Select the symptoms reported by the user.",
            font=("Segoe UI", 15, "bold"),
            fg="#f8fafc",
            bg="#111a2b"
        ).pack(
            anchor="w",
            padx=24
        )

        tk.Label(
            panel,
            text="The selected symptoms become facts for the AI rule engine.",
            font=("Segoe UI", 9),
            fg="#8495ad",
            bg="#111a2b",
            wraplength=390,
            justify="left"
        ).pack(
            anchor="w",
            padx=24,
            pady=(6, 18)
        )

        symptom_box = tk.Frame(
            panel,
            bg="#162238"
        )
        symptom_box.pack(
            fill="both",
            expand=True,
            padx=20
        )

        self.symptom_vars = {}

        symptoms = [
            "Fever",
            "Cough",
            "Body Ache",
            "Fatigue",
            "Sneezing",
            "Runny Nose",
            "Sore Throat",
            "Headache",
            "Stomach Pain",
            "Nausea",
            "Vomiting"
        ]

        for index, symptom in enumerate(symptoms):
            var = tk.BooleanVar()
            self.symptom_vars[symptom] = var

            row = tk.Frame(
                symptom_box,
                bg="#162238"
            )
            row.pack(
                fill="x",
                padx=15,
                pady=3
            )

            check = tk.Checkbutton(
                row,
                text=symptom,
                variable=var,
                font=("Segoe UI", 10),
                fg="#dce7f5",
                bg="#162238",
                activebackground="#162238",
                activeforeground="#ffffff",
                selectcolor="#1e3554",
                anchor="w",
                cursor="hand2"
            )
            check.pack(
                fill="x",
                pady=3
            )

        button_frame = tk.Frame(
            panel,
            bg="#111a2b"
        )
        button_frame.pack(
            fill="x",
            padx=20,
            pady=18
        )

        analyze_button = tk.Button(
            button_frame,
            text="🔍  ANALYZE SYMPTOMS",
            command=self.analyze,
            font=("Segoe UI", 11, "bold"),
            fg="#ffffff",
            bg="#0797d3",
            activebackground="#087fb1",
            activeforeground="#ffffff",
            relief="flat",
            cursor="hand2",
            pady=13
        )
        analyze_button.pack(
            fill="x"
        )

        clear_button = tk.Button(
            button_frame,
            text="Clear Selection",
            command=self.clear_selection,
            font=("Segoe UI", 9),
            fg="#b8c6d9",
            bg="#1a2940",
            activebackground="#263a58",
            activeforeground="#ffffff",
            relief="flat",
            cursor="hand2",
            pady=9
        )
        clear_button.pack(
            fill="x",
            pady=(8, 0)
        )

    def build_analysis_panel(self, parent):
        panel = tk.Frame(
            parent,
            bg="#111a2b",
            highlightbackground="#22304a",
            highlightthickness=1
        )
        panel.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

        tk.Label(
            panel,
            text="AI ANALYSIS",
            font=("Segoe UI", 10, "bold"),
            fg="#38bdf8",
            bg="#111a2b"
        ).pack(
            anchor="w",
            padx=24,
            pady=(22, 4)
        )

        tk.Label(
            panel,
            text="Explainable inference results",
            font=("Segoe UI", 15, "bold"),
            fg="#f8fafc",
            bg="#111a2b"
        ).pack(
            anchor="w",
            padx=24
        )

        tk.Label(
            panel,
            text="Forward chaining processes facts and generates conclusions from predefined rules.",
            font=("Segoe UI", 9),
            fg="#8495ad",
            bg="#111a2b"
        ).pack(
            anchor="w",
            padx=24,
            pady=(6, 16)
        )

        self.status_frame = tk.Frame(
            panel,
            bg="#162238",
            height=65
        )
        self.status_frame.pack(
            fill="x",
            padx=20,
            pady=(0, 15)
        )
        self.status_frame.pack_propagate(False)

        self.status_label = tk.Label(
            self.status_frame,
            text="Ready for symptom analysis",
            font=("Segoe UI", 11, "bold"),
            fg="#94a3b8",
            bg="#162238"
        )
        self.status_label.pack(
            anchor="w",
            padx=18,
            pady=(9, 0)
        )

        self.status_detail = tk.Label(
            self.status_frame,
            text="Select symptoms and click Analyze Symptoms.",
            font=("Segoe UI", 9),
            fg="#64748b",
            bg="#162238"
        )
        self.status_detail.pack(
            anchor="w",
            padx=18
        )

        notebook = ttk.Notebook(
            panel,
            style="Health.TNotebook"
        )
        notebook.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0, 20)
        )

        conclusion_tab = tk.Frame(
            notebook,
            bg="#0f172a"
        )
        notebook.add(
            conclusion_tab,
            text="  Conclusions  "
        )

        self.conclusion_text = self.create_text_widget(
            conclusion_tab,
            "#e2e8f0"
        )

        reasoning_tab = tk.Frame(
            notebook,
            bg="#0f172a"
        )
        notebook.add(
            reasoning_tab,
            text="  AI Reasoning  "
        )

        self.reasoning_text = self.create_text_widget(
            reasoning_tab,
            "#38bdf8"
        )

        facts_tab = tk.Frame(
            notebook,
            bg="#0f172a"
        )
        notebook.add(
            facts_tab,
            text="  Fact Base  "
        )

        self.facts_text = self.create_text_widget(
            facts_tab,
            "#86efac"
        )

    def create_text_widget(self, parent, foreground):
        frame = tk.Frame(
            parent,
            bg="#0f172a"
        )
        frame.pack(
            fill="both",
            expand=True
        )

        text = tk.Text(
            frame,
            bg="#0f172a",
            fg=foreground,
            insertbackground="#ffffff",
            font=("Consolas", 10),
            relief="flat",
            padx=18,
            pady=18,
            wrap="word",
            selectbackground="#1e4b68"
        )
        text.pack(
            fill="both",
            expand=True
        )

        return text

    def analyze(self):
        selected = []

        for symptom, var in self.symptom_vars.items():
            if var.get():
                selected.append(
                    symptom.lower().replace(" ", "_")
                )

        if not selected:
            messagebox.showwarning(
                "No Symptoms Selected",
                "Please select at least one symptom."
            )
            return

        system = ExpertSystem()

        for symptom in selected:
            system.add_fact(symptom)

        system.forward_chain()

        self.display_results(
            system,
            selected
        )

    def display_results(self, system, selected):
        self.conclusion_text.delete(
            "1.0",
            tk.END
        )

        self.reasoning_text.delete(
            "1.0",
            tk.END
        )

        self.facts_text.delete(
            "1.0",
            tk.END
        )

        original_facts = set(selected)

        inferred = [
            fact
            for fact in system.facts
            if fact not in original_facts
        ]

        self.status_label.config(
            text="Analysis completed",
            fg="#4ade80"
        )

        self.status_detail.config(
            text=f"{len(selected)} symptom(s) processed • "
                 f"{len(inferred)} conclusion(s) generated"
        )

        self.conclusion_text.insert(
            tk.END,
            "SELECTED SYMPTOMS\n"
        )

        self.conclusion_text.insert(
            tk.END,
            "─" * 45 + "\n\n"
        )

        for symptom in selected:
            self.conclusion_text.insert(
                tk.END,
                "● " +
                symptom.replace("_", " ").title() +
                "\n"
            )

        self.conclusion_text.insert(
            tk.END,
            "\nINFERRED CONCLUSIONS\n"
        )

        self.conclusion_text.insert(
            tk.END,
            "─" * 45 + "\n\n"
        )

        if inferred:
            for fact in sorted(inferred):
                self.conclusion_text.insert(
                    tk.END,
                    "◆ " +
                    fact.replace("_", " ").title() +
                    "\n"
                )
        else:
            self.conclusion_text.insert(
                tk.END,
                "No rule-based conclusion was generated.\n"
            )

        self.reasoning_text.insert(
            tk.END,
            "AI INFERENCE / REASONING LOG\n"
        )

        self.reasoning_text.insert(
            tk.END,
            "─" * 55 + "\n\n"
        )

        if system.inference_log:
            for index, step in enumerate(
                system.inference_log,
                start=1
            ):
                self.reasoning_text.insert(
                    tk.END,
                    f"{index}. {step}\n\n"
                )
        else:
            self.reasoning_text.insert(
                tk.END,
                "No rules were triggered.\n"
            )

        self.facts_text.insert(
            tk.END,
            "FINAL FACT BASE\n"
        )

        self.facts_text.insert(
            tk.END,
            "─" * 45 + "\n\n"
        )

        for fact in sorted(system.facts):
            self.facts_text.insert(
                tk.END,
                "• " +
                fact.replace("_", " ").title() +
                "\n"
            )

    def clear_selection(self):
        for var in self.symptom_vars.values():
            var.set(False)

        self.conclusion_text.delete(
            "1.0",
            tk.END
        )

        self.reasoning_text.delete(
            "1.0",
            tk.END
        )

        self.facts_text.delete(
            "1.0",
            tk.END
        )

        self.status_label.config(
            text="Ready for symptom analysis",
            fg="#94a3b8"
        )

        self.status_detail.config(
            text="Select symptoms and click Analyze Symptoms."
        )


def main():
    root = tk.Tk()
    HealthCheckApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()