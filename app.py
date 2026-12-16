from dash import Dash, dcc, html, Input, Output, callback
import plotly.express as px
import pandas as pd, numpy as np

# (build df and fig exactly as in the notebook setup)
fig = px.scatter(df, x="revenue", y="profit", color="region")

app = Dash(__name__)
app.layout = html.Div([
    dcc.Graph(id="g", figure=fig),
    html.Pre(id="details"),
])

@callback(Output("details", "children"), Input("g", "clickData"))
def show_click(data):
    return "Click a point" if data is None else str(data["points"][0])

if __name__ == "__main__":
    app.run(debug=True)