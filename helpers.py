import streamlit as st
import pandas as pd
from datetime import datetime


# ---------------------------------------------------
# Dashboard Header
# ---------------------------------------------------

def dashboard_header():

    st.title("📄 Offer Generation & E-Sign Analytics Dashboard")

    st.markdown("""
    ### Trust Layer Analytics

    Analyze recruitment performance, monitor offer generation,
    evaluate Time-to-Hire, and demonstrate E-Sign verification
    with tamper-evidence.
    """)

    st.markdown("---")


# ---------------------------------------------------
# Sidebar Filters
# ---------------------------------------------------

def sidebar_filters(df):

    st.sidebar.header("Dashboard Filters")

    filtered = df.copy()

    # -------------------------------
    # Month
    # -------------------------------

    if "Month" in filtered.columns:

        months = sorted(filtered["Month"].dropna().unique())

        selected = st.sidebar.multiselect(
            "Month",
            months,
            default=months
        )

        filtered = filtered[
            filtered["Month"].isin(selected)
        ]

    # -------------------------------
    # BU Region
    # -------------------------------

    if "BU Region" in filtered.columns:

        regions = sorted(filtered["BU Region"].dropna().unique())

        selected = st.sidebar.multiselect(
            "Business Unit Region",
            regions,
            default=regions
        )

        filtered = filtered[
            filtered["BU Region"].isin(selected)
        ]

    # -------------------------------
    # Status
    # -------------------------------

    if "Status" in filtered.columns:

        status = sorted(filtered["Status"].dropna().unique())

        selected = st.sidebar.multiselect(
            "Status",
            status,
            default=status
        )

        filtered = filtered[
            filtered["Status"].isin(selected)
        ]

    return filtered


# ---------------------------------------------------
# KPI Card
# ---------------------------------------------------

def metric_card(title, value):

    st.metric(
        label=title,
        value=value
    )


# ---------------------------------------------------
# Date Formatter
# ---------------------------------------------------

def format_date(value):

    if pd.isna(value):
        return "-"

    return value.strftime("%d-%b-%Y")


# ---------------------------------------------------
# Days Formatter
# ---------------------------------------------------

def format_days(value):

    if pd.isna(value):
        return "-"

    return f"{int(value)} Days"


# ---------------------------------------------------
# Number Formatter
# ---------------------------------------------------

def format_number(value):

    if pd.isna(value):
        return "-"

    if isinstance(value, float):
        return f"{value:,.2f}"

    return f"{value:,}"


# ---------------------------------------------------
# Download CSV
# ---------------------------------------------------

def download_csv(df):

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(

        label="📥 Download Filtered Dataset",

        data=csv,

        file_name="filtered_recruitment_data.csv",

        mime="text/csv"

    )


# ---------------------------------------------------
# Show DataFrame
# ---------------------------------------------------

def show_table(df):

    st.dataframe(

        df,

        use_container_width=True,

        height=500

    )


# ---------------------------------------------------
# Empty Dataset Warning
# ---------------------------------------------------

def no_data():

    st.warning(

        "No records available for the selected filters."

    )


# ---------------------------------------------------
# Dashboard Footer
# ---------------------------------------------------

def dashboard_footer():

    st.markdown("---")

    st.caption(

        "Offer Generation & E-Sign Analytics Dashboard | Trust Layer | Streamlit"

    )


# ---------------------------------------------------
# Timestamp
# ---------------------------------------------------

def current_timestamp():

    return datetime.now().strftime(

        "%d-%b-%Y %H:%M:%S"

    )


# ---------------------------------------------------
# Search Box
# ---------------------------------------------------

def search_dataframe(df):

    search = st.text_input(
        "🔍 Search Offer ID"
    )

    if search:

        df = df[
            df["ID"].astype(str).str.contains(
                search,
                case=False
            )
        ]

    return df