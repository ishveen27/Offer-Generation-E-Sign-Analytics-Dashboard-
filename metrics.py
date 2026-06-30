import pandas as pd


# ---------------------------------------------------
# Dashboard KPIs
# ---------------------------------------------------

def calculate_kpis(df):

    total_positions = len(df)

    filled_positions = df["Filled"].notna().sum()

    open_positions = total_positions - filled_positions

    offers_generated = df["Offered"].notna().sum()

    avg_hire = round(df["Time to Hire"].mean(), 2)

    median_hire = round(df["Time to Hire"].median(), 2)

    fastest = df["Time to Hire"].min()

    slowest = df["Time to Hire"].max()

    completion_rate = round(
        (filled_positions / total_positions) * 100,
        2
    )

    return {

        "Total Positions": total_positions,

        "Filled Positions": filled_positions,

        "Open Positions": open_positions,

        "Offers Generated": offers_generated,

        "Average Time to Hire": avg_hire,

        "Median Time to Hire": median_hire,

        "Fastest Hire": fastest,

        "Slowest Hire": slowest,

        "Completion Rate": completion_rate

    }


# ---------------------------------------------------
# Status Summary
# ---------------------------------------------------

def status_summary(df):

    summary = (

        df["Status"]

        .fillna("Unknown")

        .value_counts()

        .reset_index()

    )

    summary.columns = [

        "Status",

        "Count"

    ]

    return summary


# ---------------------------------------------------
# Monthly Summary
# ---------------------------------------------------

def monthly_summary(df):

    summary = (

        df.groupby("Month")["Time to Hire"]

        .mean()

        .reset_index()

    )

    summary.rename(

        columns={

            "Time to Hire":

            "Average Time to Hire"

        },

        inplace=True

    )

    return summary


# ---------------------------------------------------
# Region Summary
# ---------------------------------------------------

def region_summary(df):

    summary = (

        df.groupby("BU Region")["Time to Hire"]

        .mean()

        .reset_index()

    )

    summary.rename(

        columns={

            "Time to Hire":

            "Average Time to Hire"

        },

        inplace=True

    )

    summary = summary.sort_values(
    "Average Time to Hire",
    ascending=False
).head(10)

    return summary



# ---------------------------------------------------
# Pipeline Analysis
# ---------------------------------------------------

def stage_analysis(df):

    return {

        "Approval → Sourcing":

        round(df["Approval to Sourcing"].mean(),2),

        "Sourcing → Interview":

        round(df["Sourcing to Interview"].mean(),2),

        "Interview → Offer":

        round(df["Interview to Offer"].mean(),2),

        "Offer → Filled":

        round(df["Offer to Filled"].mean(),2)

    }


# ---------------------------------------------------
# Offer Analytics
# ---------------------------------------------------

def offer_summary(df):

    generated = df["Offered"].notna().sum()

    completed = df["Filled"].notna().sum()

    pending = generated - completed

    return {

        "Offers Generated": generated,

        "Offers Completed": completed,

        "Offers Pending": pending

    }


# ---------------------------------------------------
# E-Sign Analytics
# ---------------------------------------------------

def esign_summary(df):

    signed = df["Filled"].notna().sum()

    pending = df["Filled"].isna().sum()

    verified = signed

    return {

        "Signed": signed,

        "Pending": pending,

        "Verified": verified

    }


# ---------------------------------------------------
# Dashboard Summary
# ---------------------------------------------------

def dashboard_summary(df):

    return {

        "kpis": calculate_kpis(df),

        "status": status_summary(df),

        "monthly": monthly_summary(df),

        "regions": region_summary(df),

        "pipeline": stage_analysis(df),

        "offers": offer_summary(df),

        "esign": esign_summary(df)

    }