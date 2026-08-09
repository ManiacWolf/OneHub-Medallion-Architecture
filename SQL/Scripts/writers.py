import os
import pandas as pd


def save_dataframe(df, folder, filename):
    """
    Save a DataFrame as CSV.

    Parameters
    ----------
    df : pandas.DataFrame
    folder : Path
    filename : str
    """

    os.makedirs(folder, exist_ok=True)

    filepath = folder / filename

    df.to_csv(
        filepath,
        index=False
    )

    print(f"✅ Saved {filename}")