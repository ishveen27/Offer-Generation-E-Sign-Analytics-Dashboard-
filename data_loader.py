import os
import pandas as pd


MONTHS = [
    "January-2014.csv",
    "February-2014.csv",
    "March-2014.csv",
    "April-2014.csv",
    "May-2014.csv",
    "June-2014.csv",
    "July-2014.csv",
    "August-2014.csv",
    "September-2014.csv",
    "October-2014.csv",
    "November-2014.csv",
    "December-2014.csv"
]


def load_data(folder="data"):

    frames = []

    for file in MONTHS:

        path = os.path.join(folder, file)

        if os.path.exists(path):

            df = pd.read_csv(path)

            df["Month"] = file.replace(".csv", "")

            frames.append(df)

    if not frames:
        raise FileNotFoundError("No CSV files found.")

    df = pd.concat(frames, ignore_index=True)

    return df


def clean_data(df):

    df.columns = df.columns.str.strip()

    date_cols = [
        "Approved",
        "On hold",
        "Sourcing start",
        "Interview start",
        "Interview end",
        "Offered",
        "Filled"
    ]

    for col in date_cols:

        if col in df.columns:

            df[col] = pd.to_datetime(
                df[col],
                errors="coerce"
            )

    df.drop_duplicates(inplace=True)

    return df


def create_features(df):

    df["Time to Hire"] = (
        df["Filled"] -
        df["Approved"]
    ).dt.days

    df["Approval to Sourcing"] = (
        df["Sourcing start"] -
        df["Approved"]
    ).dt.days

    df["Sourcing to Interview"] = (
        df["Interview start"] -
        df["Sourcing start"]
    ).dt.days

    df["Interview to Offer"] = (
        df["Offered"] -
        df["Interview end"]
    ).dt.days

    df["Offer to Filled"] = (
        df["Filled"] -
        df["Offered"]
    ).dt.days

    return df


def get_dataset():

    df = load_data()

    df = clean_data(df)

    df = create_features(df)

    return df