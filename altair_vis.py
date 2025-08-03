import altair as alt
import pandas as pd
from common import clean_lists

data = pd.read_csv("data.csv", usecols=["season", "exit_day"])

# Generate the data in a format that Altair will be ok with
exit_days = []
mat_data = []
for i in range(1, data["season"].max() + 1):
    num_contestants = data[data["season"] == i]["exit_day"].count()
    exit_days = data[data["season"] == i]["exit_day"].to_list()
    exit_days.append(0)
    exit_days.sort()
    exit_days, num_contestants = clean_lists(exit_days, num_contestants)
    for day, number in zip(exit_days, num_contestants):
        mat_data.append({"x": day, "y": number, "season": i})

highlight = alt.selection_point(on="pointerover", fields=["season"], nearest=True)

base = alt.Chart(alt.Data(values=mat_data)).encode(
    x=alt.X("x", type="quantitative").title("Day"),
    y=alt.Y("y", type="quantitative").title("Number of Contestants Remaining"),
    color=alt.Color("season:N").title("Season"),
    tooltip=[alt.Tooltip("season:N", title="Season")],
)

points = (
    base.mark_circle()
    .encode(opacity=alt.value(0))
    .add_params(highlight)
    .properties(
        width="container",
        height=600,
        title=[
            "Number of Contestants Remaining on Each Day on Alone Seasons 1-11",
        ],
    )
)

lines = base.mark_line(point=True, interpolate="step-after").encode(
    size=alt.when(~highlight).then(alt.value(1)).otherwise(alt.value(3))
)

(points + lines).save("alone_altair.html")
