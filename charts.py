import plotly.express as px
import plotly.graph_objects as go


# -------------------------------------------------------
# Monthly Hiring Trend
# -------------------------------------------------------

def monthly_trend(monthly_df):

    fig = px.line(

        monthly_df,

        x="Month",

        y="Average Time to Hire",

        markers=True,

        title="Monthly Average Time-to-Hire"

    )

    fig.update_layout(

        template="plotly_white",

        xaxis_title="Month",

        yaxis_title="Days",

        height=450

    )

    return fig


# -------------------------------------------------------
# Time-to-Hire Histogram
# -------------------------------------------------------

def hire_distribution(df):

    fig = px.histogram(

        df,

        x="Time to Hire",

        nbins=20,

        title="Time-to-Hire Distribution"

    )

    fig.update_layout(

        template="plotly_white",

        height=450

    )

    return fig


# -------------------------------------------------------
# Status Pie Chart
# -------------------------------------------------------

def status_chart(status_df):

    fig = px.pie(

        status_df,

        names="Status",

        values="Count",

        hole=.45,

        title="Recruitment Status"

    )

    fig.update_layout(

        height=450

    )

    return fig


# -------------------------------------------------------
# BU Region Analysis
# -------------------------------------------------------

def region_chart(region_df):

    fig = px.bar(

        region_df,

        x="Average Time to Hire",

        y="BU Region",

        orientation="h",

        title="Average Time-to-Hire by BU Region"

    )

    fig.update_layout(

        template="plotly_white",

        height=500

    )

    return fig


# -------------------------------------------------------
# Recruitment Funnel
# -------------------------------------------------------

def recruitment_funnel(df):

    stages = [

        "Approved",

        "Sourcing",

        "Interview",

        "Offer",

        "Filled"

    ]

    values = [

        df["Approved"].notna().sum(),

        df["Sourcing start"].notna().sum(),

        df["Interview start"].notna().sum(),

        df["Offered"].notna().sum(),

        df["Filled"].notna().sum()

    ]

    fig = go.Figure(

        go.Funnel(

            y=stages,

            x=values

        )

    )

    fig.update_layout(

        title="Recruitment Funnel",

        height=500

    )

    return fig


# -------------------------------------------------------
# Stage Duration
# -------------------------------------------------------

def stage_duration(stage_data):

    fig = px.bar(

        x=list(stage_data.keys()),

        y=list(stage_data.values()),

        title="Average Stage Duration"

    )

    fig.update_layout(

        template="plotly_white",

        xaxis_title="Hiring Stage",

        yaxis_title="Days",

        height=450

    )

    return fig


# -------------------------------------------------------
# Offer Status
# -------------------------------------------------------

def offer_chart(offers):

    labels = [

        "Completed",

        "Pending"

    ]

    values = [

        offers["Offers Completed"],

        offers["Offers Pending"]

    ]

    fig = go.Figure(

        go.Pie(

            labels=labels,

            values=values,

            hole=.45

        )

    )

    fig.update_layout(

        title="Offer Status",

        height=450

    )

    return fig


# -------------------------------------------------------
# Heatmap
# -------------------------------------------------------

def hiring_heatmap(df):

    heat = df.pivot_table(

        values="Time to Hire",

        index="BU Region",

        columns="Month",

        aggfunc="mean"

    )

    fig = px.imshow(

        heat,

        text_auto=True,

        aspect="auto",

        title="Time-to-Hire Heatmap"

    )

    fig.update_layout(

        height=550

    )

    return fig


# -------------------------------------------------------
# Gauge
# -------------------------------------------------------

def time_gauge(avg):

    fig = go.Figure(

        go.Indicator(

            mode="gauge+number",

            value=avg,

            title={"text":"Average Time-to-Hire"},

            gauge={

                "axis":{"range":[0,120]}

            }

        )

    )

    fig.update_layout(

        height=350

    )

    return fig


# -------------------------------------------------------
# Verification Gauge
# -------------------------------------------------------

def verification_gauge():

    fig = go.Figure(

        go.Indicator(

            mode="gauge+number",

            value=100,

            title={"text":"Verification Success (%)"},

            gauge={

                "axis":{"range":[0,100]}

            }

        )

    )

    fig.update_layout(

        height=350

    )

    return fig


# -------------------------------------------------------
# Monthly Offers
# -------------------------------------------------------

def monthly_offer_chart(df):

    offers = (

        df.groupby("Month")["Offered"]

        .count()

        .reset_index()

    )

    offers.columns = [

        "Month",

        "Offers"

    ]

    fig = px.bar(

        offers,

        x="Month",

        y="Offers",

        title="Monthly Offers Generated"

    )

    fig.update_layout(

        template="plotly_white",

        height=450

    )

    return fig