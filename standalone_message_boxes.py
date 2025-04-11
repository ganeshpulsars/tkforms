from tkinter import Tk, messagebox


def askyesno(title: str = None, prompt: str = None, **options) -> bool:
    root = Tk()
    root.withdraw()
    if title is None:
        title = "Confirmation"
    if prompt is None:
        prompt = "Are you sure"
    response = messagebox.askyesno(title, prompt, **options)
    root.destroy()

    return response
