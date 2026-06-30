import streamlit as st
import pandas as pd

from utils.data_loader import get_dataset
from utils.metrics import dashboard_summary
from utils.helpers import (
    dashboard_header,
    sidebar_filters,
    metric_card,
    no_data,
    download_csv
)
from utils.charts import (
    monthly_trend,
    recruitment_funnel,
    status_chart,
    time_gauge,
    verification_gauge,
)
from utils.security import (
    create_offer_document,
    create_offer_hash,
    verify_offer,
    simulate_tampering,
    verification_report,
    verification_status
)

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Offer Generation & E-Sign Analytics Dashboard",
    page_icon="📄",
    layout="wide"
)

# --------------------------------------------------
# Custom CSS
# --------------------------------------------------

st.markdown("""
<style>

.main{
    background-color:#F8FAFC;
}

div[data-testid="metric-container"]{
    background:white;
    border-radius:12px;
    padding:15px;
    border-left:6px solid #2563EB;
    box-shadow:0px 2px 8px rgba(0,0,0,.08);
}

h1,h2,h3{
    color:#1E3A8A;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# Load Dataset
# --------------------------------------------------

@st.cache_data
def load():

    return get_dataset()

try:

    df = load()

except Exception as e:

    st.error(e)

    st.stop()

# --------------------------------------------------
# Sidebar
# --------------------------------------------------

dashboard_header()

filtered_df = sidebar_filters(df)

if filtered_df.empty:

    no_data()

    st.stop()

# --------------------------------------------------
# Dashboard Summary
# --------------------------------------------------

summary = dashboard_summary(filtered_df)

kpis = summary["kpis"]

monthly = summary["monthly"]

status = summary["status"]

pipeline = summary["pipeline"]

offers = summary["offers"]

esign = summary["esign"]

# --------------------------------------------------
# KPI Cards
# --------------------------------------------------

st.subheader("📊 Executive Dashboard")

c1,c2,c3,c4 = st.columns(4)

with c1:

    metric_card(

        "Total Positions",

        kpis["Total Positions"]

    )

with c2:

    metric_card(

        "Filled Positions",

        kpis["Filled Positions"]

    )

with c3:

    metric_card(

        "Open Positions",

        kpis["Open Positions"]

    )

with c4:

    metric_card(

        "Offers Generated",

        kpis["Offers Generated"]

    )

st.write("")

c5,c6,c7,c8 = st.columns(4)

with c5:

    metric_card(

        "Average Time-to-Hire",

        f"{kpis['Average Time to Hire']} Days"

    )

with c6:

    metric_card(

        "Median Time-to-Hire",

        f"{kpis['Median Time to Hire']} Days"

    )

with c7:

    metric_card(

        "Fastest Hire",

        f"{kpis['Fastest Hire']} Days"

    )

with c8:

    metric_card(

        "Completion Rate",

        f"{kpis['Completion Rate']} %"

    )

st.divider()

# --------------------------------------------------
# Overview Charts
# --------------------------------------------------

st.header("📈 Recruitment Overview")

left,right = st.columns((2,1))

with left:

    fig = monthly_trend(monthly)

    st.plotly_chart(

        fig,

        use_container_width=True

    )

with right:

    fig = time_gauge(

        kpis["Average Time to Hire"]

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

st.divider()

# --------------------------------------------------
# Funnel & Status
# --------------------------------------------------

left,right = st.columns(2)

with left:

    st.subheader("Recruitment Funnel")

    fig = recruitment_funnel(filtered_df)

    st.plotly_chart(

        fig,

        use_container_width=True

    )

with right:

    st.subheader("Recruitment Status")

    fig = status_chart(status)

    st.plotly_chart(

        fig,

        use_container_width=True

    )

st.divider()

# --------------------------------------------------
# Trust Layer Overview
# --------------------------------------------------

st.header("🔐 Trust Layer Overview")

sample_offer = filtered_df.iloc[0]

verification = verification_status(sample_offer)

left,right = st.columns((2,1))

with left:

    st.success("Offer Verification Status")

    st.write(
        f"**Signature Status :** {verification['Signature Status']}"
    )

    st.write(
        f"**Verification Time :** {verification['Verification Time']}"
    )

    st.write(
        f"**Hash Algorithm :** {verification['Hash Algorithm']}"
    )

with right:

    fig = verification_gauge()

    st.plotly_chart(

        fig,

        use_container_width=True

    )

st.divider()

# --------------------------------------------------
# Time-to-Hire Analytics
# --------------------------------------------------

from utils.charts import (
    hire_distribution,
    region_chart,
    stage_duration,
    hiring_heatmap,
    offer_chart,
    monthly_offer_chart,
)

st.header("📈 Time-to-Hire Analytics")

left, right = st.columns((2, 1))

with left:

    fig = hire_distribution(filtered_df)

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with right:

    st.markdown("### Hiring Performance")

    st.metric(
        "Average Time-to-Hire",
        f"{kpis['Average Time to Hire']} Days"
    )

    st.metric(
        "Median Time-to-Hire",
        f"{kpis['Median Time to Hire']} Days"
    )

    st.metric(
        "Fastest Hire",
        f"{kpis['Fastest Hire']} Days"
    )

    st.metric(
        "Slowest Hire",
        f"{kpis['Slowest Hire']} Days"
    )

st.divider()

# --------------------------------------------------
# Business Unit Analytics
# --------------------------------------------------

st.header("🌍 BU Region Analytics")

left, right = st.columns((2, 1))

with left:

    fig = region_chart(summary["regions"])

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with right:

    st.subheader("Pipeline Stage Duration")

    fig = stage_duration(pipeline)

    st.plotly_chart(
        fig,
        use_container_width=True
    )

st.divider()

# --------------------------------------------------
# Heatmap
# --------------------------------------------------

st.header("🔥 Recruitment Heatmap")

fig = hiring_heatmap(filtered_df)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.divider()

# --------------------------------------------------
# Offer Generation Analytics
# --------------------------------------------------

st.header("📄 Offer Generation Analytics")

c1, c2, c3 = st.columns(3)

with c1:

    st.metric(
        "Offers Generated",
        offers["Offers Generated"]
    )

with c2:

    st.metric(
        "Offers Completed",
        offers["Offers Completed"]
    )

with c3:

    st.metric(
        "Offers Pending",
        offers["Offers Pending"]
    )

left, right = st.columns(2)

with left:

    fig = offer_chart(offers)

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with right:

    fig = monthly_offer_chart(filtered_df)

    st.plotly_chart(
        fig,
        use_container_width=True
    )

st.divider()

# --------------------------------------------------
# E-Sign Verification
# --------------------------------------------------

from utils.security import (
    create_offer_hash,
    verify_offer,
    simulate_tampering,
    verification_report
)

st.header("✍️ E-Sign Verification")

selected_offer = st.selectbox(
    "Select Offer ID",
    filtered_df["ID"].astype(str).unique()
)

selected_row = filtered_df[
    filtered_df["ID"].astype(str) == selected_offer
].iloc[0]

st.write("### Offer Details")

col1, col2 = st.columns(2)

with col1:

    st.write("**Business Unit**")
    st.write(selected_row["BU Region"])

    st.write("**Status**")
    st.write(selected_row["Status"])

    st.write("**Approved**")
    st.write(selected_row["Approved"])

    st.write("**Offer Date**")
    st.write(selected_row["Offered"])

with col2:

    st.write("**Filled Date**")
    st.write(selected_row["Filled"])

    verification = verification_status(selected_row)

    st.write("**Signature Status**")
    st.success(
        verification["Signature Status"]
    )

    st.write("**Hash Algorithm**")
    st.info(
        verification["Hash Algorithm"]
    )

st.divider()

# --------------------------------------------------
# SHA-256 Verification
# --------------------------------------------------

st.subheader("🔐 SHA-256 Verification")

stored_hash = create_offer_hash(selected_row)

st.code(stored_hash)

if st.button("Verify Offer"):

    original_document = create_offer_document(selected_row)

    result = verify_offer(
        stored_hash,
        original_document
    )

    if result["Tampered"]:

        st.error("❌ Tampering Detected")

    else:

        st.success("✅ Document Verified")

    st.write("### Current Hash")

    st.code(result["Current Hash"])

st.divider()

# --------------------------------------------------
# Tamper Simulation
# --------------------------------------------------

st.subheader("🛡 Tamper-Evidence Demonstration")

if st.button("Simulate Tampering"):

    tampered_document = simulate_tampering(selected_row)

    st.warning("Offer document modified.")

    st.text_area(
        "Modified Offer",
        tampered_document,
        height=250
    )

    result = verify_offer(
        stored_hash,
        tampered_document
    )

    st.write("### Modified Hash")

    st.code(result["Current Hash"])

    if result["Tampered"]:

        st.error("🚨 Tampering Detected")

    else:

        st.success("✅ Document Verified")

st.divider()

# --------------------------------------------------
# Verification Report
# --------------------------------------------------

st.header("📋 Verification Report")

report = verification_report(

    selected_row

)

report_df = pd.DataFrame(

    report.items(),

    columns=[

        "Property",

        "Value"

    ]

)

st.dataframe(

    report_df,

    use_container_width=True,

    hide_index=True

)

st.divider()

# --------------------------------------------------
# Raw Data Explorer
# --------------------------------------------------

st.header("📊 Recruitment Data Explorer")

search = st.text_input(
    "Search Offer ID"
)

display_df = filtered_df.copy()

if search:

    display_df = display_df[
        display_df["ID"].astype(str).str.contains(
            search,
            case=False
        )
    ]

st.dataframe(

    display_df,

    use_container_width=True,

    height=500

)

download_csv(display_df)

st.divider()

# --------------------------------------------------
# PDF Report
# --------------------------------------------------

from reports.report_generator import generate_report

st.header("📄 Dashboard Report")

st.write("""
Generate a complete recruitment analytics report including:

- Dashboard KPIs
- Time-to-Hire Analytics
- Recruitment Pipeline
- Offer Generation
- E-Sign Verification
- Tamper-Evidence Summary
""")

if st.button("Generate PDF Report"):

    pdf = generate_report(

        kpis,

        pipeline,

        verification

    )

    with open(pdf, "rb") as file:

        st.download_button(

            label="📥 Download PDF Report",

            data=file,

            file_name=pdf,

            mime="application/pdf"

        )

st.divider()

# --------------------------------------------------
# Dashboard Summary
# --------------------------------------------------

st.header("📊 Executive Summary")

summary_df = pd.DataFrame({

    "Metric":[

        "Total Positions",

        "Filled Positions",

        "Open Positions",

        "Offers Generated",

        "Average Time-to-Hire",

        "Completion Rate"

    ],

    "Value":[

        kpis["Total Positions"],

        kpis["Filled Positions"],

        kpis["Open Positions"],

        kpis["Offers Generated"],

        f"{kpis['Average Time to Hire']} Days",

        f"{kpis['Completion Rate']} %"

    ]

})

st.dataframe(

    summary_df,

    use_container_width=True,

    hide_index=True

)

st.divider()


# --------------------------------------------------
# Trust Layer Summary
# --------------------------------------------------

st.header("🔐 Trust Layer Summary")

c1,c2,c3,c4 = st.columns(4)

with c1:
    st.metric(
        "Hash Algorithm",
        "SHA-256"
    )

with c2:
    st.metric(
        "Verification",
        "Enabled"
    )

with c3:
    st.metric(
        "Tamper Detection",
        "Active"
    )

with c4:
    st.metric(
        "Verification Rate",
        "100%"
    )

st.info("""

This dashboard demonstrates tamper-evidence using
SHA-256 hashing.

Every offer document is converted into a unique
cryptographic hash.

If even a single character changes,
the hash changes completely,
allowing tampering to be detected.

""")

st.divider()
