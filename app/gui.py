import tkinter as tk
from tkinter import ttk, messagebox
import customtkinter as ctk

from core.model import (
    predict_performance,
    get_performance_category
)

from core.database import (
    initialize_database,
    add_student,
    get_all_students,
    search_students,
    delete_student
)


# ---------------- APPEARANCE ----------------

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class StudentPredictionApp:

    def __init__(self, root):

        self.root = root

        self.root.title("AI Student Performance Prediction")
        self.root.geometry("1200x800")
        self.root.minsize(1050, 720)

        self.root.configure(fg_color="#0b1120")

        initialize_database()

        self.create_styles()
        self.create_header()
        self.create_main_area()
        self.create_form()
        self.create_right_area()

        self.refresh_history()

    # ---------------- STYLES ----------------

    def create_styles(self):

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="#172033",
            foreground="#e2e8f0",
            fieldbackground="#172033",
            rowheight=38,
            borderwidth=0,
            font=("Arial", 10)
        )

        style.configure(
            "Treeview.Heading",
            background="#263550",
            foreground="#93c5fd",
            font=("Arial", 10, "bold"),
            relief="flat"
        )

        style.map(
            "Treeview",
            background=[("selected", "#2563eb")],
            foreground=[("selected", "white")]
        )

    # ---------------- HEADER ----------------

    def create_header(self):

        header = ctk.CTkFrame(
            self.root,
            fg_color="#111c35",
            corner_radius=0,
            height=110
        )

        header.pack(fill="x")
        header.pack_propagate(False)

        ctk.CTkLabel(
            header,
            text="AI STUDENT PERFORMANCE",
            font=("Arial", 26, "bold"),
            text_color="#f8fafc"
        ).pack(pady=(22, 5))

        ctk.CTkLabel(
            header,
            text="Intelligent Academic Performance Prediction System",
            font=("Arial", 12),
            text_color="#93c5fd"
        ).pack()

    # ---------------- MAIN AREA ----------------

    def create_main_area(self):

        self.main = ctk.CTkFrame(
            self.root,
            fg_color="transparent"
        )

        self.main.pack(
            fill="both",
            expand=True,
            padx=22,
            pady=20
        )

        self.main.grid_columnconfigure(0, weight=0)
        self.main.grid_columnconfigure(1, weight=1)
        self.main.grid_rowconfigure(0, weight=1)

    # ---------------- FORM ----------------

    def create_form(self):

        self.form_frame = ctk.CTkFrame(
            self.main,
            fg_color="#172033",
            corner_radius=18,
            width=340
        )

        self.form_frame.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(0, 18)
        )

        self.form_frame.grid_propagate(False)

        ctk.CTkLabel(
            self.form_frame,
            text="Student Information",
            font=("Arial", 19, "bold"),
            text_color="#f8fafc"
        ).pack(
            anchor="w",
            padx=20,
            pady=(20, 12)
        )

        self.form_scroll = ctk.CTkScrollableFrame(
            self.form_frame,
            fg_color="transparent"
        )

        self.form_scroll.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=(0, 5)
        )

        self.entries = {}

        fields = [
            ("Student Name", "name"),
            ("Attendance (%)", "attendance"),
            ("Study Hours / Day", "study_hours"),
            ("Previous Score", "previous_score"),
            ("Assignments (%)", "assignments"),
            ("Sleep Hours", "sleep_hours")
        ]

        for label, key in fields:

            ctk.CTkLabel(
                self.form_scroll,
                text=label,
                font=("Arial", 12, "bold"),
                text_color="#cbd5e1"
            ).pack(
                anchor="w",
                padx=10,
                pady=(10, 4)
            )

            entry = ctk.CTkEntry(
                self.form_scroll,
                height=40,
                corner_radius=10,
                border_width=1,
                border_color="#334155",
                fg_color="#0f172a",
                text_color="white",
                placeholder_text=f"Enter {label.lower()}"
            )

            entry.pack(
                fill="x",
                padx=10,
                pady=(0, 5)
            )

            self.entries[key] = entry

        # Fixed buttons

        button_frame = ctk.CTkFrame(
            self.form_frame,
            fg_color="transparent"
        )

        button_frame.pack(
            fill="x",
            padx=18,
            pady=15
        )

        ctk.CTkButton(
            button_frame,
            text="PREDICT PERFORMANCE",
            command=self.predict,
            height=45,
            corner_radius=12,
            fg_color="#2563eb",
            hover_color="#1d4ed8",
            font=("Arial", 12, "bold")
        ).pack(
            fill="x",
            pady=5
        )

        ctk.CTkButton(
            button_frame,
            text="CLEAR FORM",
            command=self.clear_form,
            height=40,
            corner_radius=12,
            fg_color="#334155",
            hover_color="#475569",
            font=("Arial", 11, "bold")
        ).pack(
            fill="x",
            pady=5
        )

    # ---------------- RIGHT AREA ----------------

    def create_right_area(self):

        self.right_frame = ctk.CTkFrame(
            self.main,
            fg_color="transparent"
        )

        self.right_frame.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

        self.right_frame.grid_columnconfigure(0, weight=1)
        self.right_frame.grid_rowconfigure(1, weight=1)

        self.create_result_area()
        self.create_history_area()

    # ---------------- RESULT AREA ----------------

    def create_result_area(self):

        result_frame = ctk.CTkFrame(
            self.right_frame,
            fg_color="#172033",
            corner_radius=18
        )

        result_frame.grid(
            row=0,
            column=0,
            sticky="ew",
            pady=(0, 16)
        )

        ctk.CTkLabel(
            result_frame,
            text="AI Prediction Result",
            font=("Arial", 19, "bold"),
            text_color="#f8fafc"
        ).pack(pady=(18, 5))

        self.score_label = ctk.CTkLabel(
            result_frame,
            text="-- / 100",
            font=("Arial", 42, "bold"),
            text_color="#60a5fa"
        )

        self.score_label.pack(pady=5)

        self.category_label = ctk.CTkLabel(
            result_frame,
            text="Waiting for prediction...",
            font=("Arial", 15, "bold"),
            text_color="#e2e8f0"
        )

        self.category_label.pack(pady=5)

        self.info_label = ctk.CTkLabel(
            result_frame,
            text="Enter student information to start.",
            font=("Arial", 11),
            text_color="#94a3b8",
            wraplength=600
        )

        self.info_label.pack(pady=(5, 18))

    # ---------------- HISTORY AREA ----------------

    def create_history_area(self):

        history_frame = ctk.CTkFrame(
            self.right_frame,
            fg_color="#172033",
            corner_radius=18
        )

        history_frame.grid(
            row=1,
            column=0,
            sticky="nsew"
        )

        history_frame.grid_columnconfigure(0, weight=1)
        history_frame.grid_rowconfigure(2, weight=1)

        # Title

        ctk.CTkLabel(
            history_frame,
            text="Prediction History",
            font=("Arial", 19, "bold"),
            text_color="#f8fafc"
        ).grid(
            row=0,
            column=0,
            sticky="w",
            padx=18,
            pady=(16, 8)
        )

        # Search controls

        search_frame = ctk.CTkFrame(
            history_frame,
            fg_color="transparent"
        )

        search_frame.grid(
            row=1,
            column=0,
            sticky="ew",
            padx=15,
            pady=8
        )

        search_frame.grid_columnconfigure(0, weight=1)

        self.search_entry = ctk.CTkEntry(
            search_frame,
            height=38,
            corner_radius=10,
            placeholder_text="Search student..."
        )

        self.search_entry.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=(0, 7)
        )

        ctk.CTkButton(
            search_frame,
            text="Search",
            width=85,
            height=38,
            corner_radius=10,
            command=self.search,
            fg_color="#2563eb",
            hover_color="#1d4ed8"
        ).grid(
            row=0,
            column=1,
            padx=3
        )

        ctk.CTkButton(
            search_frame,
            text="Show All",
            width=85,
            height=38,
            corner_radius=10,
            command=self.refresh_history,
            fg_color="#334155",
            hover_color="#475569"
        ).grid(
            row=0,
            column=2,
            padx=3
        )

        # History table

        table_frame = tk.Frame(
            history_frame,
            bg="#172033"
        )

        table_frame.grid(
            row=2,
            column=0,
            sticky="nsew",
            padx=15,
            pady=8
        )

        table_frame.grid_columnconfigure(0, weight=1)
        table_frame.grid_rowconfigure(0, weight=1)

        columns = (
            "ID",
            "Name",
            "Score",
            "Category",
            "Date"
        )

        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="extended"
        )

        for column in columns:

            self.tree.heading(
                column,
                text=column
            )

            self.tree.column(
                column,
                width=100,
                minwidth=70,
                anchor="center"
            )

        self.tree.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.tree.yview
        )

        scrollbar.grid(
            row=0,
            column=1,
            sticky="ns"
        )

        self.tree.configure(
            yscrollcommand=scrollbar.set
        )

        # Bottom delete button

        bottom_frame = ctk.CTkFrame(
            history_frame,
            fg_color="transparent"
        )

        bottom_frame.grid(
            row=3,
            column=0,
            sticky="e",
            padx=15,
            pady=(5, 15)
        )

        self.delete_button = ctk.CTkButton(
            bottom_frame,
            text="Delete Selected",
            command=self.delete_selected,
            width=85,
            height=38,
            corner_radius=10,
            fg_color="#dc2626",
            hover_color="#b91c1c",
            font=("Arial", 11, "bold")
        )

        self.delete_button.pack(side="right", padx=3)

    # ---------------- VALIDATION ----------------

    def validate_input(self):

        values = {}

        name = self.entries["name"].get().strip()

        if not name:
            raise ValueError("Please enter student name.")

        values["name"] = name

        numeric_fields = [
            "attendance",
            "study_hours",
            "previous_score",
            "assignments",
            "sleep_hours"
        ]

        for field in numeric_fields:

            text = self.entries[field].get().strip()

            if not text:
                raise ValueError(
                    f"Please enter {field.replace('_', ' ')}."
                )

            try:
                number = float(text)

            except ValueError:
                raise ValueError(
                    f"{field.replace('_', ' ')} must be a number."
                )

            values[field] = number

        if not 0 <= values["attendance"] <= 100:
            raise ValueError("Attendance must be between 0 and 100.")

        if not 0.5 <= values["study_hours"] <= 24:
            raise ValueError("Study hours must be between 0.5 and 24.")

        if not 0 <= values["previous_score"] <= 100:
            raise ValueError("Previous score must be between 0 and 100.")

        if not 0 <= values["assignments"] <= 100:
            raise ValueError("Assignments must be between 0 and 100.")

        if not 0 <= values["sleep_hours"] <= 24:
            raise ValueError("Sleep hours must be between 0 and 24.")

        return values

    # ---------------- PREDICTION ----------------

    def predict(self):

        try:

            data = self.validate_input()

            features = {
                key: data[key]
                for key in [
                    "attendance",
                    "study_hours",
                    "previous_score",
                    "assignments",
                    "sleep_hours"
                ]
            }

            score = predict_performance(features)

            category = get_performance_category(score)

            add_student(
                data,
                score,
                category
            )

            self.score_label.configure(
                text=f"{score} / 100"
            )

            self.category_label.configure(
                text=category
            )

            self.info_label.configure(
                text=f"Prediction completed for {data['name']}."
            )

            self.refresh_history()

            messagebox.showinfo(
                "Prediction Complete",
                f"Student: {data['name']}\n"
                f"Predicted Score: {score}\n"
                f"Performance: {category}"
            )

        except ValueError as error:

            messagebox.showerror(
                "Input Error",
                str(error)
            )

        except Exception as error:

            messagebox.showerror(
                "Application Error",
                str(error)
            )

    # ---------------- CLEAR FORM ----------------

    def clear_form(self):

        for entry in self.entries.values():
            entry.delete(0, tk.END)

        self.score_label.configure(
            text="-- / 100"
        )

        self.category_label.configure(
            text="Waiting for prediction..."
        )

        self.info_label.configure(
            text="Enter student information to start."
        )

    # ---------------- HISTORY ----------------

    def refresh_history(self):

        self.load_table(get_all_students())

    def search(self):

        keyword = self.search_entry.get().strip()

        if not keyword:
            self.refresh_history()
            return

        results = search_students(keyword)

        self.load_table(results)

    def load_table(self, results):

        for item in self.tree.get_children():
            self.tree.delete(item)

        for row in results:

            self.tree.insert(
                "",
                "end",
                values=row
            )

    # ---------------- DELETE ----------------

    def delete_selected(self):

        selected = self.tree.selection()

        if not selected:

            messagebox.showwarning(
                "Selection Required",
                "Please select a student first."
            )

            return

        confirmation = messagebox.askyesno(
            "Confirm Delete",
            f"Are you sure you want to delete "
            f"{len(selected)} selected record(s)?"
        )

        if confirmation:

            try:

                for item in selected:

                    values = self.tree.item(
                        item,
                        "values"
                    )

                    delete_student(int(values[0]))

                self.refresh_history()

                messagebox.showinfo(
                    "Deleted",
                    "Selected student record(s) deleted successfully."
                )

            except Exception as error:

                messagebox.showerror(
                    "Delete Error",
                    str(error)
                )