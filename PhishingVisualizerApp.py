import wx
from matplotlib.backends.backend_wxagg import FigureCanvasWxAgg
from data_loader import DataLoader
from visualization import Visualizer


class PhishingVisualizerApp(wx.Frame):

    def __init__(self):
        super().__init__(
            None,
            title="Phishing Website Data Visualizer",
            size=(650, 400)
        )

        self.loader = DataLoader()
        self.visualizer = Visualizer()
        self.df = None

        panel = wx.Panel(self)
        sizer = wx.BoxSizer(wx.VERTICAL)

        title = wx.StaticText(
            panel,
            label="Phishing Website Data Visualizer"
        )

        font = title.GetFont()
        font.SetPointSize(18)
        font.SetWeight(wx.FONTWEIGHT_BOLD)
        title.SetFont(font)

        self.open_button = wx.Button(panel, label="Open Dataset")
        self.graph_button = wx.Button(panel, label="Generate Bar Chart")
        self.graph_button.Disable()

        self.status = wx.StaticText(
            panel, label="Please select a dataset."
        )

        sizer.AddStretchSpacer()

        for widget in [title, self.open_button,
                       self.status, self.graph_button]:
            sizer.Add(widget, 0, wx.ALIGN_CENTER | wx.ALL, 15)

        sizer.AddStretchSpacer()
        panel.SetSizer(sizer)

        self.open_button.Bind(wx.EVT_BUTTON, self.open_dataset)
        self.graph_button.Bind(wx.EVT_BUTTON, self.show_graph)

        self.Centre()

    def open_dataset(self, event):
        with wx.FileDialog(
            self,
            "Open Dataset",
            wildcard="ARFF files (*.arff)|*.arff",
            style=wx.FD_OPEN | wx.FD_FILE_MUST_EXIST
        ) as dialog:

            if dialog.ShowModal() == wx.ID_CANCEL:
                return

            try:
                self.df = self.loader.load_data(dialog.GetPath())
                counts = self.loader.calculate_counts(self.df)

                self.status.SetLabel(
                    f"Total websites: {len(self.df)}\n"
                    f"Legitimate: {counts[0]}\n"
                    f"Suspicious: {counts[1]}\n"
                    f"Phishing: {counts[2]}"
                )

                self.graph_button.Enable()
                self.status.GetParent().Layout()

            except Exception as error:
                self.df = None
                self.graph_button.Disable()
                self.status.SetLabel("Dataset loading failed.")

                wx.MessageBox(
                    str(error), "Dataset Error",
                    wx.OK | wx.ICON_ERROR
                )

    def show_graph(self, event):
        try:
            counts = self.loader.calculate_counts(self.df)
            figure = self.visualizer.create_chart(counts)

            window = wx.Frame(
                self,
                title="Website Classification Results",
                size=(750, 550)
            )

            panel = wx.Panel(window)
            canvas = FigureCanvasWxAgg(panel, -1, figure)

            sizer = wx.BoxSizer(wx.VERTICAL)
            sizer.Add(canvas, 1, wx.EXPAND)
            panel.SetSizer(sizer)

            window.Show()
            canvas.draw()

        except Exception as error:
            wx.MessageBox(
                str(error), "Graph Error",
                wx.OK | wx.ICON_ERROR
            )