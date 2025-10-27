from . import MainForm


class QuickTestForm(MainForm):
    def __init__(self):
        super().__init__()
        self.title("QuickTestForm")

    def setup_ui(self):
        try:
            super().setup_ui()

            self.txtLogbox = self.add_logbox(self.frmLeft, width=50)
            self.frmControlbox = self.add_controlbox(self.frmRight)
            self.frmControlPlate = self.add_controlPlate(self.frmControlbox)
        except Exception as e:
            raise e
