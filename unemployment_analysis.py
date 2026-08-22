# ============================================================
# TASK 2: UNEMPLOYMENT ANALYSIS WITH PYTHON
# Streamlit Application
# ============================================================

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Unemployment Analysis",
    page_icon="📊",
    layout="wide"
)


# ============================================================
# TITLE
# ============================================================

st.title("📊 Unemployment Analysis with Python")

st.write(
    "This application analyzes unemployment rate data using "
    "Python, Pandas, NumPy, Matplotlib, and Streamlit."
)

st.divider()


# ============================================================
# DEMO DATASET
# ============================================================

def create_demo_data():

    dates = pd.date_range(
        start="2018-01-01",
        end="2024-12-01",
        freq="MS"
    )

    np.random.seed(42)

    values = []

    for date in dates:

        if date.year < 2020:
            rate = np.random.uniform(5.0, 7.0)

        elif date.year <= 2021:
            rate = np.random.uniform(7.0, 12.0)

        elif date.year == 2022:
            rate = np.random.uniform(5.5, 7.0)

        elif date.year == 2023:
            rate = np.random.uniform(5.0, 6.5)

        else:
            rate = np.random.uniform(4.5, 6.0)

        values.append(round(rate, 2))

    demo_df = pd.DataFrame({
        "date": dates,
        "unemployment_rate": values
    })

    return demo_df


# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.header("⚙️ Data Settings")

uploaded_file = st.sidebar.file_uploader(
    "Upload Unemployment CSV",
    type=["csv"]
)

use_demo = st.sidebar.checkbox(
    "Use Demo Dataset",
    value=False
)


# ============================================================
# LOAD DATA
# ============================================================

if uploaded_file is not None:

    try:

        df = pd.read_csv(uploaded_file)

        st.sidebar.success(
            "CSV uploaded successfully!"
        )

    except Exception as error:

        st.error(
            f"Unable to read the uploaded CSV: {error}"
        )

        df = create_demo_data()

elif use_demo:

    df = create_demo_data()

    st.sidebar.info(
        "Demo unemployment dataset is being used."
    )

else:

    st.info(
        "👈 Upload your unemployment CSV from the sidebar "
        "or select **Use Demo Dataset** to run the project."
    )

    st.warning(
        "Your current iris_predictions.csv is an Iris "
        "classification file, not an unemployment dataset. "
        "It will not be used."
    )

    df = create_demo_data()

    st.info(
        "A demo dataset is currently displayed so the "
        "Streamlit application can run without errors."
    )


# ============================================================
# CLEAN COLUMN NAMES
# ============================================================

df.columns = (
    df.columns
    .astype(str)
    .str.strip()
    .str.lower()
    .str.replace(" ", "_", regex=False)
    .str.replace("-", "_", regex=False)
)


# ============================================================
# DETECT COLUMNS
# ============================================================

date_column = None
unemployment_column = None
region_column = None


# Possible date columns
date_candidates = [
    "date",
    "month",
    "time",
    "period",
    "timestamp",
    "year_month"
]


# Possible unemployment columns
unemployment_candidates = [
    "unemployment_rate",
    "unemployment",
    "unemployment_percentage",
    "unemployment_percent",
    "estimated_unemployment_rate",
    "rate",
    "unemployment_rate_"
]


# Possible region columns
region_candidates = [
    "region",
    "state",
    "area",
    "region_name",
    "state_name",
    "location"
]


# Detect date column
for column in date_candidates:

    if column in df.columns:

        date_column = column
        break


# Detect unemployment column
for column in unemployment_candidates:

    if column in df.columns:

        unemployment_column = column
        break


# Search unemployment keyword
if unemployment_column is None:

    for column in df.columns:

        if "unemployment" in column:

            unemployment_column = column
            break


# Detect region
for column in region_candidates:

    if column in df.columns:

        region_column = column
        break


# ============================================================
# DEMO DATA HAS KNOWN COLUMNS
# ============================================================

if (
    unemployment_column is None
    and "unemployment_rate" in df.columns
):

    unemployment_column = "unemployment_rate"


if (
    date_column is None
    and "date" in df.columns
):

    date_column = "date"


# ============================================================
# DATASET OVERVIEW
# ============================================================

st.header("📋 Dataset Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "Total Records",
        len(df)
    )

with col2:

    st.metric(
        "Total Columns",
        len(df.columns)
    )

with col3:

    st.metric(
        "Missing Values",
        int(df.isnull().sum().sum())
    )

with col4:

    st.metric(
        "Duplicate Rows",
        int(df.duplicated().sum())
    )


# ============================================================
# DISPLAY RAW DATA
# ============================================================

st.subheader("🔍 Dataset Preview")

st.dataframe(
    df.head(20),
    use_container_width=True
)


# ============================================================
# COLUMN INFORMATION
# ============================================================

with st.expander("📌 Detected Columns"):

    st.write(
        "Available columns:"
    )

    st.write(
        list(df.columns)
    )

    st.write(
        "Date column:",
        date_column
    )

    st.write(
        "Unemployment column:",
        unemployment_column
    )

    st.write(
        "Region column:",
        region_column
    )


# ============================================================
# CHECK UNEMPLOYMENT COLUMN
# ============================================================

if unemployment_column is None:

    st.error(
        "❌ No unemployment-rate column could be detected."
    )

    st.write(
        "Please upload a CSV containing a column such as:"
    )

    st.code(
        "unemployment_rate"
    )

    st.stop()


# ============================================================
# DATA CLEANING
# ============================================================

st.header("🧹 Data Cleaning")

clean_df = df.copy()


# Convert unemployment column to numeric
clean_df[unemployment_column] = (
    clean_df[unemployment_column]
    .astype(str)
    .str.replace("%", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.strip()
)

clean_df[unemployment_column] = pd.to_numeric(
    clean_df[unemployment_column],
    errors="coerce"
)


# Convert date
if date_column is not None:

    clean_df[date_column] = pd.to_datetime(
        clean_df[date_column],
        errors="coerce"
    )


# Remove missing unemployment values
before_rows = len(clean_df)

clean_df = clean_df.dropna(
    subset=[unemployment_column]
)

removed_rows = before_rows - len(clean_df)


# Remove duplicates
duplicates_removed = clean_df.duplicated().sum()

clean_df = clean_df.drop_duplicates()


# Sort by date
if date_column is not None:

    clean_df = clean_df.sort_values(
        by=date_column
    )


col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "Rows Before Cleaning",
        before_rows
    )

with col2:

    st.metric(
        "Missing Rows Removed",
        removed_rows
    )

with col3:

    st.metric(
        "Duplicates Removed",
        int(duplicates_removed)
    )


st.success(
    "✅ Data cleaning completed successfully."
)


# ============================================================
# CLEANED DATA
# ============================================================

st.subheader("Cleaned Dataset")

st.dataframe(
    clean_df.head(20),
    use_container_width=True
)


# ============================================================
# STATISTICS
# ============================================================

st.header("📈 Unemployment Statistics")

unemployment = clean_df[
    unemployment_column
]


col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "Average",
        f"{unemployment.mean():.2f}%"
    )

with col2:

    st.metric(
        "Minimum",
        f"{unemployment.min():.2f}%"
    )

with col3:

    st.metric(
        "Maximum",
        f"{unemployment.max():.2f}%"
    )

with col4:

    st.metric(
        "Median",
        f"{unemployment.median():.2f}%"
    )


# ============================================================
# STATISTICAL SUMMARY
# ============================================================

st.subheader("Statistical Summary")

stats = unemployment.describe()

stats_df = pd.DataFrame({
    "Statistic": stats.index,
    "Value": stats.values
})

st.dataframe(
    stats_df.round(2),
    use_container_width=True
)


# ============================================================
# TREND ANALYSIS
# ============================================================

st.header("📉 Unemployment Trend")

if date_column is not None:

    trend_df = clean_df[
        [date_column, unemployment_column]
    ].dropna()

    if len(trend_df) > 0:

        fig, ax = plt.subplots(
            figsize=(12, 5)
        )

        ax.plot(
            trend_df[date_column],
            trend_df[unemployment_column],
            marker="o",
            markersize=3
        )

        ax.set_title(
            "Unemployment Rate Over Time"
        )

        ax.set_xlabel("Date")

        ax.set_ylabel(
            "Unemployment Rate (%)"
        )

        ax.grid(True)

        plt.xticks(
            rotation=45
        )

        plt.tight_layout()

        st.pyplot(fig)

        plt.close(fig)

    else:

        st.warning(
            "No valid date information is available."
        )

else:

    st.warning(
        "No date column was detected, so a time-series "
        "trend cannot be displayed."
    )


# ============================================================
# COVID-19 ANALYSIS
# ============================================================

st.header("🦠 COVID-19 Impact Analysis")

if date_column is not None:

    covid_start = pd.Timestamp(
        "2020-03-01"
    )

    covid_end = pd.Timestamp(
        "2021-12-31"
    )

    covid_df = clean_df[
        (clean_df[date_column] >= covid_start)
        &
        (clean_df[date_column] <= covid_end)
    ]

    if len(covid_df) > 0:

        covid_average = covid_df[
            unemployment_column
        ].mean()

        covid_maximum = covid_df[
            unemployment_column
        ].max()

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "COVID Average",
                f"{covid_average:.2f}%"
            )

        with col2:

            st.metric(
                "COVID Maximum",
                f"{covid_maximum:.2f}%"
            )

        fig, ax = plt.subplots(
            figsize=(12, 5)
        )

        ax.plot(
            covid_df[date_column],
            covid_df[unemployment_column],
            marker="o"
        )

        ax.set_title(
            "Unemployment During COVID-19"
        )

        ax.set_xlabel("Date")

        ax.set_ylabel(
            "Unemployment Rate (%)"
        )

        ax.grid(True)

        plt.xticks(
            rotation=45
        )

        plt.tight_layout()

        st.pyplot(fig)

        plt.close(fig)

    else:

        st.info(
            "No data between March 2020 and December 2021 "
            "was found."
        )

else:

    st.info(
        "COVID-19 time-period analysis requires a date column."
    )


# ============================================================
# SEASONAL ANALYSIS
# ============================================================

st.header("🌦️ Seasonal / Monthly Analysis")

if date_column is not None:

    seasonal_df = clean_df.copy()

    seasonal_df["month"] = (
        seasonal_df[date_column].dt.month
    )

    monthly_average = (
        seasonal_df
        .groupby("month")[unemployment_column]
        .mean()
    )

    if len(monthly_average) > 0:

        fig, ax = plt.subplots(
            figsize=(10, 5)
        )

        ax.plot(
            monthly_average.index,
            monthly_average.values,
            marker="o"
        )

        ax.set_title(
            "Average Unemployment Rate by Month"
        )

        ax.set_xlabel("Month")

        ax.set_ylabel(
            "Average Unemployment Rate (%)"
        )

        ax.set_xticks(
            range(1, 13)
        )

        ax.grid(True)

        plt.tight_layout()

        st.pyplot(fig)

        plt.close(fig)

        highest_month = (
            monthly_average.idxmax()
        )

        lowest_month = (
            monthly_average.idxmin()
        )

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Highest Average Month",
                str(highest_month)
            )

        with col2:

            st.metric(
                "Lowest Average Month",
                str(lowest_month)
            )

    else:

        st.info(
            "Monthly analysis could not be calculated."
        )

else:

    st.info(
        "Seasonal analysis requires a date column."
    )


# ============================================================
# REGIONAL ANALYSIS
# ============================================================

st.header("🗺️ Regional Analysis")

if region_column is not None:

    regional_average = (
        clean_df
        .groupby(region_column)[
            unemployment_column
        ]
        .mean()
        .sort_values(
            ascending=False
        )
    )

    if len(regional_average) > 0:

        st.dataframe(
            regional_average
            .round(2)
            .reset_index()
            .rename(
                columns={
                    unemployment_column:
                    "Average Unemployment Rate"
                }
            ),
            use_container_width=True
        )

        fig, ax = plt.subplots(
            figsize=(12, 6)
        )

        regional_average.plot(
            kind="bar",
            ax=ax
        )

        ax.set_title(
            "Average Unemployment Rate by Region"
        )

        ax.set_xlabel("Region")

        ax.set_ylabel(
            "Average Unemployment Rate (%)"
        )

        plt.xticks(
            rotation=45,
            ha="right"
        )

        plt.tight_layout()

        st.pyplot(fig)

        plt.close(fig)

else:

    st.info(
        "No region/state column was detected in this dataset."
    )


# ============================================================
# COVID COMPARISON
# ============================================================

st.header("🔄 Pre-COVID vs COVID vs Post-COVID")

if date_column is not None:

    pre_covid = clean_df[
        clean_df[date_column]
        < pd.Timestamp("2020-03-01")
    ]

    covid_period = clean_df[
        (clean_df[date_column]
         >= pd.Timestamp("2020-03-01"))
        &
        (clean_df[date_column]
         <= pd.Timestamp("2021-12-31"))
    ]

    post_covid = clean_df[
        clean_df[date_column]
        > pd.Timestamp("2021-12-31")
    ]

    comparison_data = {}

    if len(pre_covid) > 0:

        comparison_data["Pre-COVID"] = (
            pre_covid[unemployment_column].mean()
        )

    if len(covid_period) > 0:

        comparison_data["COVID Period"] = (
            covid_period[unemployment_column].mean()
        )

    if len(post_covid) > 0:

        comparison_data["Post-COVID"] = (
            post_covid[unemployment_column].mean()
        )

    if len(comparison_data) > 0:

        comparison_df = pd.DataFrame(
            {
                "Period": list(
                    comparison_data.keys()
                ),
                "Average Unemployment Rate": list(
                    comparison_data.values()
                )
            }
        )

        st.dataframe(
            comparison_df.round(2),
            use_container_width=True
        )

        fig, ax = plt.subplots(
            figsize=(9, 5)
        )

        ax.bar(
            comparison_df["Period"],
            comparison_df[
                "Average Unemployment Rate"
            ]
        )

        ax.set_title(
            "Average Unemployment Rate Comparison"
        )

        ax.set_xlabel("Period")

        ax.set_ylabel(
            "Average Unemployment Rate (%)"
        )

        plt.tight_layout()

        st.pyplot(fig)

        plt.close(fig)

    else:

        st.info(
            "There is not enough date information "
            "for COVID comparison."
        )

else:

    st.info(
        "COVID comparison requires a date column."
    )


# ============================================================
# KEY INSIGHTS
# ============================================================

st.header("💡 Key Insights")

average_rate = unemployment.mean()
minimum_rate = unemployment.min()
maximum_rate = unemployment.max()

highest_index = unemployment.idxmax()
lowest_index = unemployment.idxmin()

highest_record = clean_df.loc[
    highest_index
]

lowest_record = clean_df.loc[
    lowest_index
]

st.write(
    f"**1. Average unemployment rate:** "
    f"{average_rate:.2f}%"
)

st.write(
    f"**2. Highest unemployment rate:** "
    f"{maximum_rate:.2f}%"
)

st.write(
    f"**3. Lowest unemployment rate:** "
    f"{minimum_rate:.2f}%"
)

if date_column is not None:

    highest_date = highest_record[
        date_column
    ]

    lowest_date = lowest_record[
        date_column
    ]

    st.write(
        f"**4. Highest unemployment was recorded around:** "
        f"{highest_date.strftime('%B %Y')}"
    )

    st.write(
        f"**5. Lowest unemployment was recorded around:** "
        f"{lowest_date.strftime('%B %Y')}"
    )

if (
    date_column is not None
    and len(covid_df) > 0
):

    st.write(
        f"**6. Average unemployment during COVID-19:** "
        f"{covid_average:.2f}%"
    )


# ============================================================
# DOWNLOAD CLEANED DATA
# ============================================================

st.header("📥 Download Cleaned Dataset")

csv_data = clean_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="⬇️ Download Cleaned CSV",
    data=csv_data,
    file_name="cleaned_unemployment_data.csv",
    mime="text/csv"
)


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "Task 2: Unemployment Analysis with Python | "
    "Data Cleaning • Exploration • Visualization • COVID-19 Analysis"
)