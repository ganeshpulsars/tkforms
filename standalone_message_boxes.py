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


def show_exception(e: Exception, tb_str: str | None = None, title: str | None = None) -> None:
    """
    Displays an exception message dialog using Tkinter's messagebox.

    Parameters:
        e (Exception): The exception object to display.
        tb_str (str | None, optional): Optional traceback string or additional detail to show in the dialog.
        title (str | None, optional): Optional title for the dialog. If not provided, the exception's class name is used.

    Behavior:
        - Constructs a messagebox with the exception message and optional details.
        - Uses the exception type name as the title if none is provided.
        - Displays the messagebox with an error icon.
        - If an error occurs while showing the dialog, it is re-raised.

    Returns:
        None
    TODO:
        1. switch on detail only in dev mode
        2. Copy detail to clipboard/ logbox
    """
    try:
        title = type(e).__name__ if title is None else title
        msgbox = messagebox.Message(default=messagebox.OK, title=title, message=str(e), icon=messagebox.ERROR, detail=tb_str)
        msgbox.show()
    except Exception as e:
        raise e


def show_error(err: str, title: str = "Error") -> None:
    try:
        messagebox.showerror(title, err)
    except Exception as e:
        raise e


def show_info(info: str, title: str = "Information") -> None:
    try:
        messagebox.showinfo(title, info)
    except Exception as e:
        raise e
