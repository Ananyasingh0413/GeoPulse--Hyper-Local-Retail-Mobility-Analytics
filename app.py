
from pathlib import Path
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import pydeck as pdk
import h3

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="GeoPulse | Retail Mobility Analytics",
    page_icon="📍",
    layout="wide"
)

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"
OUTPUTS = BASE / "outputs"

# ---------------- LOAD DATA ----------------

@st.cache_data
def load_data():
    gps = pd.read_csv(DATA / "geopulse_gps_data.csv")
    stores = pd.read_csv(DATA / "geopulse_store_locations.csv")
    spatial = pd.read_csv(OUTPUTS / "day19_spatial_analysis.csv")
    performance = pd.read_csv(OUTPUTS / "day13_store_performance.csv")
    movement = pd.read_csv(OUTPUTS / "day16_store_movement.csv")
    ranking = pd.read_csv(OUTPUTS / "day18_store_performance_ranking.csv")

    gps["Timestamp"] = pd.to_datetime(gps["Timestamp"])
    spatial["Within_Catchment"] = (
        spatial["Within_Catchment"].astype(str).str.lower().eq("true")
    )

    return gps, stores, spatial, performance, movement, ranking


try:
    gps, stores, spatial, performance, movement, ranking = load_data()
except Exception as error:
    st.error(f"Could not load project data: {error}")
    st.stop()

# ---------------- HEADER ----------------

st.title("📍 GeoPulse")
st.subheader("Hyper-Local Retail Mobility Analytics")
st.caption(
    "Interactive geospatial intelligence dashboard | "
    "Python • Pandas • H3 • PyDeck • Plotly"
)

# ---------------- SIDEBAR FILTERS ----------------

st.sidebar.title("Dashboard Controls")

min_date = gps["Timestamp"].min().date()
max_date = gps["Timestamp"].max().date()

date_range = st.sidebar.date_input(
    "Select date range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date = end_date = date_range

selected_hour = st.sidebar.slider(
    "Select hour",
    min_value=0,
    max_value=23,
    value=23
)

selected_stores = st.sidebar.multiselect(
    "Select stores",
    options=stores["StoreName"].tolist(),
    default=stores["StoreName"].tolist()
)

resolution = st.sidebar.slider(
    "H3 Hexagon Resolution",
    min_value=4,
    max_value=9,
    value=7
)

# ---------------- FILTER GPS DATA ----------------

filtered_gps = gps[
    (gps["Timestamp"].dt.date >= start_date) &
    (gps["Timestamp"].dt.date <= end_date) &
    (gps["Timestamp"].dt.hour <= selected_hour)
].copy()

filtered_stores = stores[
    stores["StoreName"].isin(selected_stores)
].copy()

# ---------------- KPI METRICS ----------------

total_records = len(filtered_gps)
total_stores = len(filtered_stores)

proximity_devices = spatial.loc[
    spatial["Within_Catchment"], "DeviceID"
].nunique()

active_stores = performance["StoreName"].nunique()
activation_rate = (active_stores / len(stores) * 100) if len(stores) else 0

st.markdown("### Executive Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("GPS Records", total_records)
c2.metric("Retail Stores", total_stores)
c3.metric("500m Proximity Matches", proximity_devices)
c4.metric("Store Activation", f"{activation_rate:.0f}%")

st.divider()

# ---------------- TABS ----------------

overview, geo, store_tab, movement_tab, insights = st.tabs([
    "📊 Overview",
    "🌐 3D Hexagon Map",
    "🏬 Store Analysis",
    "🚶 Movement Analysis",
    "💡 Business Insights"
])

# ---------------- OVERVIEW ----------------

with overview:
    st.markdown("### GPS Activity Over Time")

    if not filtered_gps.empty:
        hourly = (
            filtered_gps.groupby(filtered_gps["Timestamp"].dt.floor("h"))
            .size()
            .reset_index(name="GPS Records")
        )
        hourly.columns = ["Timestamp", "GPS Records"]

        fig = px.line(
            hourly,
            x="Timestamp",
            y="GPS Records",
            markers=True,
            title="Hourly GPS Records"
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("No GPS records available for the selected filters.")

    st.markdown("### GPS Data Preview")
    st.dataframe(filtered_gps, use_container_width=True)

# ---------------- 3D HEXAGON MAP ----------------

with geo:
    st.markdown("### 3D H3 Hexagonal Heatmap")
    st.write(
        "Hexagons represent the number of GPS records in each "
        "geographical cell. Height indicates record density."
    )

    if filtered_gps.empty:
        st.warning("No GPS data available for the selected filters.")
    else:
        hex_data = filtered_gps.copy()

        hex_data["hex_id"] = hex_data.apply(
            lambda row: h3.latlng_to_cell(
                row["Lat"], row["Long"], resolution
            ),
            axis=1
        )

        hex_counts = (
            hex_data.groupby("hex_id")
            .size()
            .reset_index(name="record_count")
        )

        hex_counts["polygon"] = hex_counts["hex_id"].apply(
            lambda cell: [
                [lng, lat]
                for lat, lng in h3.cell_to_boundary(cell)
            ]
        )

        hex_layer = pdk.Layer(
            "PolygonLayer",
            data=hex_counts,
            get_polygon="polygon",
            get_elevation="record_count * 150",
            get_fill_color="[40, 140, 220, 180]",
            get_line_color="[255, 255, 255, 160]",
            extruded=True,
            wireframe=True,
            pickable=True,
            auto_highlight=True
        )

        gps_layer = pdk.Layer(
            "ScatterplotLayer",
            data=filtered_gps,
            get_position="[Long, Lat]",
            get_radius=35,
            get_fill_color="[255, 120, 30, 200]",
            pickable=True
        )

        store_layer = pdk.Layer(
            "ScatterplotLayer",
            data=filtered_stores,
            get_position="[Long, Lat]",
            get_radius=100,
            get_fill_color="[220, 40, 40, 230]",
            get_line_color="[255, 255, 255]",
            line_width_min_pixels=2,
            stroked=True,
            pickable=True
        )

        view = pdk.ViewState(
            latitude=float(filtered_gps["Lat"].mean()),
            longitude=float(filtered_gps["Long"].mean()),
            zoom=10,
            pitch=50,
            bearing=0
        )

        deck = pdk.Deck(
            layers=[hex_layer, gps_layer, store_layer],
            initial_view_state=view,
            tooltip={
                "html": "<b>Hexagon:</b> {hex_id}<br/>"
                        "<b>GPS Records:</b> {record_count}",
                "style": {"color": "white"}
            },
            map_style="light"
        )

        st.pydeck_chart(deck, use_container_width=True)

        st.caption(
            "Blue 3D hexagons = GPS record density | "
            "Orange points = GPS observations | "
            "Red points = Retail stores"
        )

        st.markdown("#### Hexagon Density Data")
        st.dataframe(
            hex_counts[["hex_id", "record_count"]],
            use_container_width=True
        )

# ---------------- STORE ANALYSIS ----------------

with store_tab:
    st.markdown("### Store Performance")

    store_performance = stores.merge(
        performance[["StoreID", "Unique_Visitors"]],
        on="StoreID",
        how="left"
    )

    store_performance["Unique_Visitors"] = (
        store_performance["Unique_Visitors"].fillna(0)
    )

    store_performance = store_performance[
        store_performance["StoreName"].isin(selected_stores)
    ]

    fig = px.bar(
        store_performance,
        x="StoreName",
        y="Unique_Visitors",
        color="Unique_Visitors",
        title="Unique Visitors by Store",
        text="Unique_Visitors"
    )
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("### 500m Catchment Performance")

    catchment = stores.merge(
        ranking[["StoreID", "Devices_Within_500m"]],
        on="StoreID",
        how="left"
    )

    catchment["Devices_Within_500m"] = (
        catchment["Devices_Within_500m"].fillna(0)
    )

    catchment = catchment[
        catchment["StoreName"].isin(selected_stores)
    ]

    fig2 = px.bar(
        catchment,
        x="StoreName",
        y="Devices_Within_500m",
        title="Devices Within 500m of Each Store",
        color="Devices_Within_500m"
    )
    st.plotly_chart(fig2, use_container_width=True)

    st.dataframe(store_performance, use_container_width=True)

# ---------------- MOVEMENT ANALYSIS ----------------

with movement_tab:
    st.markdown("### Store-to-Store Distance Analysis")

    fig = px.bar(
        movement,
        x="Store_1",
        y="Distance_Meters",
        color="Store_2",
        barmode="group",
        title="Distance Between Retail Stores"
    )
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("### Customer Movement Summary")

    multi_file = OUTPUTS / "day16_multi_store_visitors.csv"

    if multi_file.exists():
        multi = pd.read_csv(multi_file)
        st.dataframe(multi, use_container_width=True)

    st.info(
        "The existing analysis found 100 unique devices and "
        "0 multi-store visitors in the synthetic dataset."
    )

# ---------------- BUSINESS INSIGHTS ----------------

with insights:
    st.markdown("### Retail Business Insights")

    st.write(
        f"- Total GPS observations in the selected period: **{total_records}**"
    )
    st.write(f"- Stores selected: **{total_stores}**")
    st.write(f"- Devices within 500m catchments: **{proximity_devices}**")
    st.write(f"- Store activation rate: **{activation_rate:.0f}%**")

    st.markdown("#### Catchment Findings")

    for _, row in catchment.iterrows():
        st.write(
            f"**{row['StoreName']}**: "
            f"{int(row['Devices_Within_500m'])} devices within 500m"
        )

    st.warning(
        "These are findings from a synthetic GPS dataset. "
        "Proximity matches indicate geographic closeness, "
        "not verified store visits or purchases."
    )

# ---------------- FOOTER ----------------

st.divider()
st.caption(
    "GeoPulse | Hyper-Local Retail Mobility Analytics | "
    "20-Day Project | Built with Python, Streamlit, H3, PyDeck and Plotly"
)
