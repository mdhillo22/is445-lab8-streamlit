# AI Disclosure: I used ChatGPT (OpenAI) on December 15, 2026. Prompt summary: Help me understand and adapt the Lab 8.1 Seattle Weather Streamlit example for Streamlit Community Cloud, following the README’s required title, axis label, chart title, and app URL changes. I will validate the app by running it, checking the requested labels and both charts, testing the brush and click interactions, and confirming the displayed URL opens the deployed app.
import streamlit as st
import altair as alt
from vega_datasets import data

st.title("Streamlit App for IS445: ID31215")
st.text("The URL for this app is: https://is445-lab8-app-6ldpprlny9ppvqhgmtywbt.streamlit.app/")

source = data.seattle_weather()

scale = alt.Scale(
    domain=["sun", "fog", "drizzle", "rain", "snow"],
    range=["#e7ba52", "#a7a7a7", "#aec7e8", "#1f77b4", "#9467bd"],
)
color = alt.Color("weather:N", scale=scale)

brush = alt.selection_interval(encodings=["x"])
click = alt.selection_point(encodings=["color"])

points = (
    alt.Chart()
    .mark_point()
    .encode(
        alt.X("monthdate(date):T", title="Date (Month Year)"),
        alt.Y(
            "temp_max:Q",
            title="Maximum Daily Temperature (C)",
            scale=alt.Scale(domain=[-5, 40]),
        ),
        color=alt.condition(brush, color, alt.value("lightgray")),
        size=alt.Size("precipitation:Q", scale=alt.Scale(range=[5, 200])),
    )
    .properties(width=550, height=300)
    .add_params(brush)
    .transform_filter(click)
)

bars = (
    alt.Chart()
    .mark_bar()
    .encode(
        x="count()",
        y="weather:N",
        color=alt.condition(click, color, alt.value("lightgray")),
    )
    .transform_filter(brush)
    .properties(width=550)
    .add_params(click)
)

chart = alt.vconcat(
    points,
    bars,
    data=source,
    title="Seattle Weather - 2007 to 2014",
)

st.altair_chart(chart, use_container_width=True)
