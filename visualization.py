import plotly
import plotly.graph_objects as go
from plotly.subplots import make_subplots

def plot_trends(df, selected_region):

    # Grouping data for each subplot
    grouped_alerts = df.groupby(["year", "region"]).size().reset_index(name="request_count")
    region_alerts = grouped_alerts[grouped_alerts["region"] == selected_region]

    # Units
    grouped_units = df.groupby(["year", "region"])["units"].sum().reset_index()
    region_units = grouped_units[grouped_units["region"] == selected_region]

    # Severity
    severity_df = df.groupby(["year", "region", "severity"]).size().reset_index(name="count")
    region_sev = severity_df[severity_df["region"] == selected_region]

    # Severity colors
    severity_colors = {
        "low": "green",
        "moderate": "yellow",
        "urgent": "red"
    }

    # Create 3-Column Subplots
    fig = make_subplots(
        rows=1, cols=3,
        shared_yaxes=False,
        subplot_titles=(
            "Number of Requests per Year",
            "Units Required per Year",
            "Severity Levels per Year"
        )
    )

    # Plot 1 — Alerts Trend (LINE)
    fig.add_trace(
        go.Scatter(
            x=region_alerts["year"], y=region_alerts["request_count"],
            mode="lines+markers", name="requests", line=dict(color="blue")
        ),
        row=1, col=1
    )

    # Plot 2 — Units Demand Trend (LINE)
    fig.add_trace(
        go.Scatter(
            x=region_units["year"], y=region_units["units"],
            mode="lines+markers", name="Units Needed", line=dict(color="purple")
        ),
        row=1, col=2
    )

    # Plot 3 — Severity Trend (BAR with color mapping)
    for sev in region_sev["severity"].unique():
        sev_data = region_sev[region_sev["severity"] == sev]
        fig.add_trace(
            go.Bar(
                x=sev_data["year"], y=sev_data["count"],
                name=sev.capitalize(),
                marker=dict(color=severity_colors.get(sev, "gray"))
            ),
            row=1, col=3
        )

    # Layout formatting
    fig.update_layout(
        height=500,
        width=1300,
        title_text=f"Blood Request Analytics for {selected_region}",
        plot_bgcolor="white",
        paper_bgcolor="white",
        legend=dict(orientation="h", y=-0.2)
    )

    fig.update_xaxes(dtick=1)
    plotly.offline.plot(fig, filename=f"visual-{selected_region}.html", auto_open=False)

    import plotly.express as px

    fig = px.bar(
        unit_group,
        x="units",
        y="requests_per_unit",
        title="Number of Requests Divided by Units Required",
        labels={"units": "Units Required", "requests_per_unit": "Requests per Unit"},
        text="requests_per_unit"
    )

    fig.update_traces(texttemplate="%{text:.2f}", textposition="outside")

    fig.show()

    return fig.show()
