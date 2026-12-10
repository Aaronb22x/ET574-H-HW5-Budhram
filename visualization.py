from matplotlib.figure import Figure


class Visualizer:

    def create_chart(self, counts):
        categories = ["Legitimate", "Suspicious", "Phishing"]
        colors = ["green", "orange", "red"]

        figure = Figure(figsize=(7, 5))
        ax = figure.add_subplot(111)

        bars = ax.bar(categories, counts, color=colors)

        ax.set_title("Website Phishing Classification")
        ax.set_xlabel("Website Classification")
        ax.set_ylabel("Number of Websites")

        ax.bar_label(bars)
        ax.grid(axis="y", alpha=0.3)
        ax.set_axisbelow(True)
        ax.margins(y=0.15)

        figure.tight_layout()

        return figure