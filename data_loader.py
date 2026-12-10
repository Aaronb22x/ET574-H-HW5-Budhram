import pandas as pd
import numpy as np
from io import StringIO


class DataLoader:

    def load_data(self, filename):
        with open(filename, "r", encoding="utf-8-sig") as file:
            lines = file.readlines()

        for index, line in enumerate(lines):
            if line.strip().lower() == "@data":
                data_start = index + 1
                break
        else:
            raise ValueError("Invalid ARFF dataset.")

        df = pd.read_csv(
            StringIO("".join(lines[data_start:])),
            header=None,
            comment="%"
        )

        if df.empty or df.shape[1] != 10:
            raise ValueError("Invalid dataset structure.")

        df = df.rename(columns={9: "Result"})

        if not df["Result"].isin([-1, 0, 1]).all():
            raise ValueError("Invalid classification values.")

        return df

    def calculate_counts(self, df):
        values = df["Result"].to_numpy()

        return np.array([
            np.sum(values == 1),
            np.sum(values == 0),
            np.sum(values == -1)
        ])


if __name__ == "__main__":
    loader = DataLoader()
    df = loader.load_data("PhishingData.arff")

    print("Total websites:", len(df))
    print("Classification counts:", loader.calculate_counts(df))