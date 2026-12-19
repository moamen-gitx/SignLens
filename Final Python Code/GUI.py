import customtkinter as ctk
from session import validate_name, validate_age, save_session


def create_main_window(app, user_name):
    for widget in app.winfo_children():
        widget.destroy()

    app.geometry("800x600")
    app.title("Sign Language Translator - " + user_name)

    tabs = ctk.CTkTabview(app)
    tabs.pack(fill="both", expand=True)

    for tab_name in ["Record", "Live", "Settings", "Report"]:
        tabs.add(tab_name)
        ctk.CTkLabel(tabs.tab(tab_name), text=tab_name + " tab").pack(pady=20)


def create_start_page():
    app = ctk.CTk()
    app.title("SignLens App")
    app.geometry("400x350")

    ctk.CTkLabel(app, text="Name:").pack(pady=(30, 5))
    name_entry = ctk.CTkEntry(app)
    name_entry.pack()

    ctk.CTkLabel(app, text="Age:").pack(pady=(15, 5))
    age_entry = ctk.CTkEntry(app)
    age_entry.pack()

    message = ctk.CTkLabel(app, text="")
    message.pack(pady=15)

    def on_start():
        name = name_entry.get()
        age = age_entry.get()
        if not validate_name(name):
            message.configure(text="Invalid name", text_color="red")
        elif not validate_age(age):
            message.configure(text="Invalid age", text_color="red")
        elif save_session(name.strip(), age):
            create_main_window(app, name.strip())
        else:
            message.configure(text="Could not save the session", text_color="red")

    ctk.CTkButton(app, text="Start", command=on_start).pack()
    return app
app = create_start_page() #not in here it should be in the main file so i should delete it
app.mainloop()