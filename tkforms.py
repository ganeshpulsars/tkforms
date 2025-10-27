"""
An interesting website: https://github.com/PaulleDemon/PyUIBuilder
"""
import os

import tkinter as tk
from tkinter import ttk
from tkinter.messagebox import askyesno

from tkinter import filedialog  # noqa: F401
from tkinter.scrolledtext import ScrolledText

from PIL import Image, ImageTk

from .mapbox import MapBox


def create_dynamic_form(form_type="mainform"):
    if form_type == "mainform":
        parent = tk.Tk
        title = "MainForm"
    elif form_type == "subform":
        parent = tk.Toplevel
        title = "SubForm"
    else:
        raise Exception(f"Unknown form type: {form_type}")

    class PlainForm(parent):
        def __init__(self):
            super().__init__()
            self.form_type = form_type
            self.title(title)
            self.width = 600
            self.height = 400
            self.footer_height = 50
            self.right_width = None
            # self.show_menu_Test = False
            self.dev_mode = False

            self._status_message = tk.StringVar()

            # bind window close event
            self.protocol("WM_DELETE_WINDOW", self.confirm_and_exit)
            self.option_add("*tearOff", False)

            # self.in_testing = False
            self.direct_exit = False

        @property
        def status_message(self):
            return self._status_message.get()

        @status_message.setter
        def status_message(self, message):
            self._status_message.set(message)

        def setup_ui(self):
            try:
                self.geometry(f"{self.compute_geometry()}")

                # Menu --------------------------------------------------------
                self.mnuMenubar = tk.Menu(self)
                self.config(menu=self.mnuMenubar)

                self.mnuMenubar.add_command(label="Exit", command=self.confirm_and_exit)

                if self.dev_mode:
                    self.mnuDev = tk.Menu(self.mnuMenubar)
                    self.mnuMenubar.insert_cascade(1, menu=self.mnuDev, label="dev")
                    self.mnuDev.add_command(label="Test", command=self.test_method)

                # if self.show_menu_Test:
                #     self.mnuMenubar.add_command(label="Test", command=self.test_method)

                # Main Frames --------------------------------------------------
                self.frmBody = tk.Frame(
                    self,
                    width=self.width,
                    height=self.height - self.footer_height,
                    bg="lightblue",
                )
                self.frmFooter = tk.Frame(self, width=self.width, height=self.footer_height, bg="green")

                self.frmBody.grid(column=1, row=1, sticky="nesw", padx=10, pady=10)
                self.frmFooter.grid(column=1, row=2, sticky="ew")
                self.columnconfigure(1, weight=1)
                self.rowconfigure(1, weight=1)

                # Frame Body components ----------------------------------------
                self.right_width = int(self.width / 2) if self.right_width is None else self.right_width
                self.left_width = self.width - self.right_width
                self.frmLeft = tk.Frame(self.frmBody, width=self.left_width, bg="yellow")
                self.frmRight = tk.Frame(self.frmBody, width=self.right_width, bg="green")
                self.frmLeft.grid(column=0, row=1, sticky="wnes")
                self.frmRight.grid(column=1, row=1, sticky="wnes")
                self.frmBody.columnconfigure(0, weight=1)
                self.frmBody.rowconfigure(1, weight=1)

                # Footer widgets -----------------------------------------------
                # Status message
                self.lblStatus = tk.Label(
                    self.frmFooter,
                    anchor="w",
                    width=int(self.width / 2),
                    textvariable=self._status_message,
                    # bg="pink",
                )
                self.lblStatus.grid(column=1, row=1, sticky="ew")
                self.status_message = "Welcome to MainFrame"

            except Exception as e:
                raise e

        def compute_geometry(self) -> str:
            try:
                # get the screen dimension
                screen_width = self.winfo_screenwidth()
                screen_height = self.winfo_screenheight()

                # find the center point
                x_offset = int(screen_width / 2 - self.width / 2)
                y_offset = int(screen_height / 2 - self.height / 2)

                # set the position of the window to the center of the screen
                geometry = f"{self.width}x{self.height}+{x_offset}+{y_offset}"
                return geometry
            except Exception as e:
                raise e

        def add_Entry_widget(
            self,
            parent,
            label_text: str,
            row: int,
            label_column: int = 1,
            entry_column: int = None,
        ):
            # label_column and entry_column parameters not tested yet
            label = tk.Label(parent, text=label_text)
            label.grid(column=label_column, row=row, padx=2, pady=2, sticky="e")
            entry = CustomEntry(parent)
            entry_column = label_column + 1 if entry_column is None else entry_column
            entry.grid(column=entry_column, row=row, padx=2, pady=2, sticky="w")

            return label, entry

        def add_logbox(self, parent, **kwargs):
            try:
                # set "wrap" to "word" if not already set
                kwargs["wrap"] = kwargs.get("wrap", "word")

                # txtLogbox = LogBox(parent, wrap="word", width=40)
                txtLogbox = LogBox(parent, **kwargs)
                txtLogbox.grid(column=0, row=0, sticky="wnes")
                parent.columnconfigure(0, weight=1)
                parent.rowconfigure(0, weight=1)

                return txtLogbox
            except Exception as e:
                raise e

        def add_mapbox(self, parent, **kwargs):
            try:
                mapbox = MapBox(parent, **kwargs)
                mapbox.pack(fill="both", expand=True)

                return mapbox
            except Exception as e:
                raise e

        def add_controlbox(self, parent):
            try:
                Controlbox = tk.Frame(parent, width=self.right_width)
                Controlbox.grid(column=1, row=1, sticky="wnes")

                parent.columnconfigure(1, weight=1)
                parent.rowconfigure(1, weight=1)
                return Controlbox
            except Exception as e:
                raise e

        def add_controlPlate(self, parent):
            try:
                parent.grid_propagate(False)
                parent.rowconfigure(0, weight=1)  # TODO: MG: See if this has to be moved out
                parent.rowconfigure(2, weight=3)

                frmControlPlate = tk.Frame(parent, padx=15, pady=15)
                # self.frmControlPlate.config(bg="yellow")
                frmControlPlate.grid(column=0, row=1, sticky="ew")
                return frmControlPlate
            except Exception as e:
                raise e

        def add_imagebox(self, parent):
            try:
                # self.imagebox = tk.Canvas(parent, bg="grey90")
                imagebox = ImageBox(parent, bg="grey90")
                imagebox.grid(row=0, column=0, sticky="nswe")

                parent.columnconfigure(0, weight=1)
                parent.rowconfigure(0, weight=1)
                return imagebox
            except Exception as e:
                raise e

        def confirm_and_exit(self):
            try:
                # if self.in_testing:
                if self.direct_exit:
                    self.destroy()  # Delete this after development is over
                    return
                # Calling of any clean-up function goes here
                answer = askyesno(title="Confirmation", message="Are you sure that you want to quit?")
                if answer:
                    self.destroy()
            except Exception as e:
                raise e

        def log(self, message: str, tags: tuple[str, ...] = None, end="\n"):
            try:
                self.txtLogbox.insert("end", str(message) + end, tags)
                self.txtLogbox.see("end")
            except Exception as e:
                raise e

        def show(self):
            try:
                self.setup_ui()
                if self.form_type == "mainform":
                    self.mainloop()
            except Exception as e:
                raise e

        def test_method(self):
            try:
                self.status_message = "Test method triggered"
                frm = SubForm()
                frm.setup_ui()
            except Exception as e:
                raise e

            # def show_WIP(self, feature="New feature"):
            #     tk.messagebox.showinfo("WIP", f"{feature} - Work In Progress")

            # def show_exception(self, e: Exception, tb_str: str | None = None, title: str | None = None) -> None:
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
            # try:
            #     title = type(e).__name__ if title is None else title
            #     msgbox = tk.messagebox.Message(default=tk.messagebox.OK, title=title, message=str(e), icon=tk.messagebox.ERROR, detail=tb_str)
            #     msgbox.show()
            # except Exception as e:
            #     raise e

        # def show_error(self, err: str, title: str = "Error") -> None:
        #     try:
        #         tk.messagebox.showerror(title, err)
        #     except Exception as e:
        #         raise e

    return PlainForm


MainForm = create_dynamic_form("mainform")
SubForm = create_dynamic_form("subform")


class LogBox(ScrolledText):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)

        self.tag_configure("highlight", background="yellow")
        self.tag_configure("error", foreground="red")
        self.tag_configure("warning", foreground="orange")
        self.tag_configure("success", foreground="green")

        # Bind the context menu to the frame
        self.bind("<Button-3>", self.show_context_menu)

        # Create a context menu
        self.context_menu = tk.Menu(self, tearoff=0)
        self.context_menu.add_command(label="Clear", command=self.clear)

    # Function to show the context menu
    def show_context_menu(self, event):
        self.context_menu.post(event.x_root, event.y_root)

    # Define a function for menu actions
    def clear(self):
        self.delete("1.0", "end")


class ImageBox(tk.Canvas):
    def __init__(self, parent, **kwargs):
        self._image = None
        self._imagetk = None
        self._image_id = None
        self._zoomed_image = None
        self._zoom_factor = 1
        self._zoom_delta = 0.2

        self.parent = parent

        super().__init__(parent, **kwargs)

        self._configure_scrollbars()
        self.bind("<ButtonPress-1>", self.move_from)
        self.bind("<B1-Motion>", self.move_to)
        self.bind("<ButtonRelease-1>", self.move_finished)
        self.bind("<MouseWheel>", self.wheel)  # with Windows and MacOS, but not Linux
        self.bind("<Button-5>", self.wheel)  # only with Linux, wheel scroll down
        self.bind("<Button-4>", self.wheel)  # only with Linux, wheel scroll up

    def _configure_scrollbars(self):
        try:
            vbar = AutoScrollbar(self.parent, orient="vertical")
            hbar = AutoScrollbar(self.parent, orient="horizontal")
            vbar.grid(row=0, column=1, sticky="ns")
            hbar.grid(row=1, column=0, sticky="we")

            self.configure(xscrollcommand=hbar.set)
            self.configure(yscrollcommand=vbar.set)

            vbar.configure(command=self.scroll_y)  # bind scrollbars to the canvas
            hbar.configure(command=self.scroll_x)

        except Exception as e:
            raise e

    def scroll_x(self, *args, **kwargs):
        """Scroll canvas horizontally and redraw the image"""
        self.xview(*args, **kwargs)  # scroll horizontally

    def scroll_y(self, *args, **kwargs):
        """Scroll canvas vertically and redraw the image"""
        self.yview(*args, **kwargs)  # scroll vertically

    def move_from(self, event):
        """Remember previous coordinates for scrolling with the mouse"""
        self.scan_mark(event.x, event.y)
        self.configure(cursor="hand2")

    def move_to(self, event):
        """Drag (move) canvas to the new position"""
        self.scan_dragto(event.x, event.y, gain=1)

    def move_finished(self, event):
        self.configure(cursor="")

    def wheel(self, event):
        try:
            # Respond to Linux (event.num) or Windows (event.delta) wheel event
            if event.num == 5 or event.delta == -120:  # scroll down
                if (self._zoom_factor - self._zoom_delta) <= 1.0e-10:  # cannot zoom down further
                    return
                self._zoom_factor -= self._zoom_delta
                self.show_image()
            elif event.num == 4 or event.delta == 120:  # scroll up
                self._zoom_factor += self._zoom_delta
                self.show_image()
            else:
                pass
        except Exception as e:
            raise e

    @property
    def optimal_zoom_factor(self):
        try:
            width, height = self.image.size
            x_factor = self.winfo_width() / width
            y_factor = self.winfo_height() / height
            return min(x_factor, y_factor)
        except Exception as e:
            raise e

    @property
    def image(self):
        return self._image

    @image.setter
    def image(self, value):
        self._image = value
        self.zoom_image()

    @property
    def imagetk(self):
        # Save in a variable to retain a reference
        self._imagetk = ImageTk.PhotoImage(self._zoomed_image)
        return self._imagetk

    def zoom_image(self):
        try:
            width, height = self.image.size
            if self._zoom_factor is None:
                self._zoom_factor = self.optimal_zoom_factor
            new_width = int(width * self._zoom_factor)
            new_height = int(height * self._zoom_factor)
            self._zoomed_image = self.image.resize((new_width, new_height), Image.LANCZOS)
            self.configure(scrollregion=self.get_scrollregion(new_width, new_height))
            return self._zoomed_image
        except Exception as e:
            raise e

    def get_scrollregion(self, new_width, new_height) -> tuple[int]:
        try:
            can_width = self.winfo_width()  # canvas width & height
            can_height = self.winfo_height()
            eff_width = max(can_width, new_width)  # effective width and height
            eff_height = max(can_height, new_height)
            x1 = 0 - (eff_width - can_width) / 2
            y1 = 0 - (eff_height - can_height) / 2
            x2 = can_width + (eff_width - can_width) / 2
            y2 = can_height + (eff_height - can_height) / 2
            return (x1, y1, x2, y2)
        except Exception as e:
            raise e

    def load_image(self, path: str | os.PathLike, zoom_factor=None) -> None:
        try:
            self.image = Image.open(path)
            self._zoom_factor = zoom_factor
            self.show_image()

        except Exception as e:
            raise e

    def show_image(self):
        try:
            self.zoom_image()
            x = self.winfo_width()
            y = self.winfo_height()
            if self._image_id:
                self.delete(self._image_id)
            self._image_id = self.create_image(int(x / 2), int(y / 2), image=self.imagetk, anchor="center")
        except Exception as e:
            raise e


class AutoScrollbar(ttk.Scrollbar):
    """A scrollbar that hides itself if it's not needed.
    Works only if you use the grid geometry manager.
    Used in ImageBox control"""

    def set(self, lo, hi):
        if float(lo) <= 0.0 and float(hi) >= 1.0:
            self.grid_remove()
        else:
            self.grid()
            ttk.Scrollbar.set(self, lo, hi)

    def pack(self, **kw):
        raise tk.TclError("Cannot use pack with this widget")

    def place(self, **kw):
        raise tk.TclError("Cannot use place with this widget")


class CustomEntry(ttk.Entry):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

    @property
    def text(self):
        return self.get()

    @text.setter
    def text(self, value):
        self.delete("0", "end")
        self.insert("0", value)

    def clear(self):
        self.delete("0", "end")


if __name__ == "__main__":
    frm = MainForm()
    # frm.title("My First Plain Form")
    frm.width = 1200
    frm.height = 600
    frm.right_width = 400
    frm.show_menu_Test = True
    frm.in_testing = True
    frm.show()
