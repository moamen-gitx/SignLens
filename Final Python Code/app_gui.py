#app_gui.py contains the windows of the program: the start page (name and age) and the control panel (Live, Settings and Report tabs)

import tkinter as tk
import customtkinter as ctk
import matplotlib
matplotlib.use("TkAgg") #the charts are drawn inside the control panel, this must be set before pyplot is imported (evaluation.py imports it)
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from session import validate_name, validate_age, save_session
import settings as stg
import report as rpt
from evaluation import plot_confusion_matrix



def create_app():
    ctk.set_appearance_mode("dark")
    app = ctk.CTk()
    app.title("SignLens")
    return app



def show_start_page(app): #shows the name and age page, returns {"name": ..., "age": ...} after a valid start, or an empty dictionary if the window was closed
    app.geometry("400x370")
    login = {}

    ctk.CTkLabel(app, text="SignLens", font=ctk.CTkFont(size=28, weight="bold")).pack(pady=(25, 0))
    ctk.CTkLabel(app, text="Sign Language Translator").pack()

    ctk.CTkLabel(app, text="Name:").pack(pady=(20, 5))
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
            login["name"] = name.strip()
            login["age"] = age
            app.quit() #ends the mainloop below, the window stays open for the control panel
        else:
            message.configure(text="Could not save the session", text_color="red")

    ctk.CTkButton(app, text="Start", command=on_start).pack()
    app.bind("<Return>", lambda event: on_start())
    app.protocol("WM_DELETE_WINDOW", app.quit) #closing the window also ends the mainloop, but without a login
    app.mainloop()
    return login



def build_panel(app, user_name, dataset, settings, words, settings_file, report_file): #replaces the start page with the control panel, dataset, settings and words are changed in place by its buttons
    for widget in app.winfo_children():
        widget.destroy()
    app.unbind("<Return>")

    app.geometry("560x640")
    app.title("SignLens - " + user_name)

    panel = {"closed": False, "figure": None}

    def on_close():
        panel["closed"] = True

    app.protocol("WM_DELETE_WINDOW", on_close)

    tabs = ctk.CTkTabview(app)
    tabs.pack(fill="both", expand=True, padx=10, pady=10)
    live_tab = tabs.add("Live")
    settings_tab = tabs.add("Settings")
    report_tab = tabs.add("Report")

    #---------------- Live tab
    ctk.CTkLabel(live_tab, text=f"User: {user_name}").pack(pady=(10, 0))

    ctk.CTkLabel(live_tab, text="Shape").pack(pady=(20, 0))
    panel["shape_label"] = ctk.CTkLabel(live_tab, text="-", font=ctk.CTkFont(size=20))
    panel["shape_label"].pack()

    ctk.CTkLabel(live_tab, text="Word").pack(pady=(20, 0))
    panel["word_label"] = ctk.CTkLabel(live_tab, text="-", font=ctk.CTkFont(size=36, weight="bold"))
    panel["word_label"].pack()

    ctk.CTkLabel(live_tab, text="Sentence").pack(pady=(20, 0))
    panel["sentence_label"] = ctk.CTkLabel(live_tab, text="", font=ctk.CTkFont(size=22), wraplength=460)
    panel["sentence_label"].pack()

    ctk.CTkButton(live_tab, text="Clear Sentence", command=words.clear).pack(pady=20)
    ctk.CTkLabel(live_tab, text="Keys in the camera window: 1-6 shape | r record | x clear shape | s save | e evaluate | c clear sentence | q quit", wraplength=460, text_color="gray").pack(pady=10)

    #---------------- Settings tab
    settings_box = ctk.CTkTextbox(settings_tab, height=340)
    settings_box.pack(fill="x", padx=10, pady=10)
    settings_box.insert("1.0", stg.settings_to_text(settings))
    settings_message = ctk.CTkLabel(settings_tab, text="", wraplength=460)
    settings_message.pack()

    def on_apply():
        settings_message.configure(text=stg.parse_typed_settings(settings_box.get("1.0", "end"), settings))

    def on_load():
        loaded_settings, message = stg.read_settings_file(settings_file)
        settings.update(loaded_settings)
        settings_box.delete("1.0", "end")
        settings_box.insert("1.0", stg.settings_to_text(settings))
        settings_message.configure(text=message)

    def on_save():
        on_apply()
        if stg.save_settings_file(settings, settings_file):
            settings_message.configure(text=f"Settings applied and saved in {settings_file}")
        else:
            settings_message.configure(text="The settings file could not be saved")

    ctk.CTkButton(settings_tab, text="Apply", command=on_apply).pack(pady=(10, 0))
    ctk.CTkButton(settings_tab, text="Load From File", command=on_load).pack(pady=(10, 0))
    ctk.CTkButton(settings_tab, text="Apply And Save To File", command=on_save).pack(pady=(10, 0))

    #---------------- Report tab
    report_message = ctk.CTkLabel(report_tab, text="Tests the recognizer on saved samples it was not compared with", wraplength=460)
    report_message.pack(pady=10)
    chart_frame = ctk.CTkFrame(report_tab)

    def on_evaluate():
        results, text = rpt.evaluate_and_save(dataset, settings, user_name, report_file)
        report_message.configure(text=f"Overall accuracy: {results['overall'] * 100:.1f} % (report saved in {report_file})")

        for widget in chart_frame.winfo_children():
            widget.destroy()
        if panel["figure"] is not None:
            plt.close(panel["figure"])

        panel["figure"] = plot_confusion_matrix(results["matrix"], results["labels"])
        panel["figure"].set_size_inches(5, 4)
        panel["figure"].axes[0].tick_params(axis="x", labelrotation=30)
        panel["figure"].tight_layout()
        canvas = FigureCanvasTkAgg(panel["figure"], master=chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    ctk.CTkButton(report_tab, text="Run Evaluation", command=on_evaluate).pack()
    chart_frame.pack(fill="both", expand=True, padx=10, pady=10)

    return panel



def update_panel(app, panel, shape_text, word_text, sentence_text): #shows the current shape, word and sentence in the Live tab, returns False when the control panel was closed
    if panel["closed"]:
        return False

    try:
        panel["shape_label"].configure(text=shape_text)
        panel["word_label"].configure(text=word_text)
        panel["sentence_label"].configure(text=sentence_text)
        app.update() #handles the clicks and redraws the window (there is no mainloop, the camera loop calls this every frame)
    except tk.TclError: #the window was destroyed
        panel["closed"] = True
        return False

    return True



def close_app(app):
    plt.close("all")
    try:
        app.destroy()
    except tk.TclError:
        pass