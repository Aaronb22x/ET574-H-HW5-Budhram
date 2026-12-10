import wx
from PhishingVisualizerApp import PhishingVisualizerApp


def main():
    app = wx.App(False)
    window = PhishingVisualizerApp()
    window.Show()
    app.MainLoop()


if __name__ == "__main__":
    main()