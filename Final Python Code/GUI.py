import customtkinter as ctk
from session import validate_name, validate_age, save_session


def create_start_page():
    app = ctk.CTk()
    app.title("SignLens App")
    app.geometry("400x350")

    ctk.CTkLabel(app, text="Enter Your Name:").pack(pady=(30, 5))
    name_entry = ctk.CTkEntry(app)
    name_entry.pack()

    ctk.CTkLabel(app, text="Enter Your Age:").pack(pady=(15, 5))
    age_entry = ctk.CTkEntry(app)
    age_entry.pack()

    message = ctk.CTkLabel(app, text="")
    message.pack(pady=15)

    def on_start():
        name = name_entry.get()
        age = age_entry.get()
        if not validate_name(name):
            message.configure(text="Invalid Name", text_color="red")
        elif not validate_age(age):
            message.configure(text="Invalid Age", text_color="red")
        elif save_session(name.strip(), age):
            message.configure(text="Welcome " + name.strip(), text_color="green")
        else:
            message.configure(text="Could Not Save The Session", text_color="red")

    ctk.CTkButton(app, text="Start", command=on_start).pack()
    return app

app = create_start_page()
app.mainloop()