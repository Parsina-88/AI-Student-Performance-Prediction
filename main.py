import customtkinter as ctk
from tkinter import messagebox

from app.gui import StudentPredictionApp
from core.database import initialize_database
from core.model import train_model


def main():

    try:
        # Initialize database
        initialize_database()

        # Train the AI model
        train_model()

        # Configure application appearance
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        # Create main application window
        root = ctk.CTk()

        # Launch application
        app = StudentPredictionApp(root)

        root.mainloop()

    except Exception as error:

        messagebox.showerror(
            "Application Error",
            str(error)
        )


if __name__ == "__main__":
    main()