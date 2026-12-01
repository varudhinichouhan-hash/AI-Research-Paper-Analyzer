import tkinter as tk
from tkinter import filedialog, messagebox

from pdf_processor import extract_text_from_pdf
from ai_explainer import ask_ai
from voice_assistant import listen, speak


paper_text = ""


def upload_pdf():

    global paper_text

    file_path = filedialog.askopenfilename(
        title="Select Research Paper",
        filetypes=[
            ("PDF Files", "*.pdf")
        ]
    )

    if not file_path:
        return

    try:

        paper_text = extract_text_from_pdf(file_path)

        status_label.config(
            text="Research paper loaded successfully!"
        )

        output_text.delete(
            "1.0",
            tk.END
        )

        output_text.insert(
            tk.END,
            "Research paper loaded successfully.\n\n"
            "You can now ask questions."
        )

    except Exception as e:

        messagebox.showerror(
            "Error",
            str(e)
        )


def ask_question():

    if not paper_text:

        messagebox.showwarning(
            "Warning",
            "Please upload a research paper first."
        )

        return

    question = question_entry.get()

    if not question:
        return

    answer = ask_ai(
        paper_text,
        question
    )

    output_text.delete(
        "1.0",
        tk.END
    )

    output_text.insert(
        tk.END,
        answer
    )


def voice_question():

    if not paper_text:

        speak(
            "Please upload a research paper first."
        )

        return

    speak(
        "Please ask your question."
    )

    question = listen()

    if not question:
        return

    question_entry.delete(
        0,
        tk.END
    )

    question_entry.insert(
        0,
        question
    )

    answer = ask_ai(
        paper_text,
        question
    )

    output_text.delete(
        "1.0",
        tk.END
    )

    output_text.insert(
        tk.END,
        answer
    )

    speak(answer)


# ---------------- GUI ----------------

root = tk.Tk()

root.title(
    "AI Research Paper Explainer"
)

root.geometry(
    "900x650"
)


title_label = tk.Label(
    root,
    text="AI Research Paper Explainer",
    font=("Arial", 24, "bold")
)

title_label.pack(
    pady=20
)


upload_button = tk.Button(
    root,
    text="Upload Research Paper",
    command=upload_pdf,
    font=("Arial", 13)
)

upload_button.pack(
    pady=10
)


status_label = tk.Label(
    root,
    text="No paper loaded",
    font=("Arial", 11)
)

status_label.pack(
    pady=5
)


question_entry = tk.Entry(
    root,
    width=80,
    font=("Arial", 13)
)

question_entry.pack(
    pady=15
)


button_frame = tk.Frame(root)

button_frame.pack()


ask_button = tk.Button(
    button_frame,
    text="Ask AI",
    command=ask_question,
    width=15,
    font=("Arial", 12)
)

ask_button.grid(
    row=0,
    column=0,
    padx=10
)


voice_button = tk.Button(
    button_frame,
    text="🎤 Voice Question",
    command=voice_question,
    width=18,
    font=("Arial", 12)
)

voice_button.grid(
    row=0,
    column=1,
    padx=10
)


output_text = tk.Text(
    root,
    height=22,
    width=100,
    font=("Arial", 12),
    wrap=tk.WORD
)

output_text.pack(
    padx=20,
    pady=20
)


root.mainloop()