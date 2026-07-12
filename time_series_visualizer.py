import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("fcc-forum-pageviews.csv", index_col="date", parse_dates=True)
df = df[(df.value >= df.value.quantile(0.025)) &
        (df.value <= df.value.quantile(0.975))]


def draw_line_plot():
    fig, ax = plt.subplots(figsize=(15,5))
    ax.plot(df.index, df.value, color="red")
    ax.set(title="Daily freeCodeCamp Forum Page Views 5/2016-12/2019",
           xlabel="Date", ylabel="Page Views")
    fig.savefig("line_plot.png")
    return fig


def draw_bar_plot():
    d = df.copy()
    d["year"] = d.index.year
    d["month"] = d.index.strftime("%B")

    months = ["January","February","March","April","May","June",
              "July","August","September","October","November","December"]

    d["month"] = pd.Categorical(d["month"], months, ordered=True)
    d = d.groupby(["year","month"]).mean().unstack()

    fig = d.plot(kind="bar", figsize=(12,8)).figure
    plt.xlabel("Years")
    plt.ylabel("Average Page Views")
    plt.legend(title="Months")
    fig.savefig("bar_plot.png")
    return fig


def draw_box_plot():
    d = df.copy().reset_index()
    d["year"] = d.date.dt.year
    d["month"] = d.date.dt.strftime("%b")

    order = ["Jan","Feb","Mar","Apr","May","Jun",
             "Jul","Aug","Sep","Oct","Nov","Dec"]

    fig, ax = plt.subplots(1,2, figsize=(20,8))

    sns.boxplot(data=d, x="year", y="value", ax=ax[0])
    sns.boxplot(data=d, x="month", y="value", order=order, ax=ax[1])

    ax[0].set(title="Year-wise Box Plot (Trend)", xlabel="Year", ylabel="Page Views")
    ax[1].set(title="Month-wise Box Plot (Seasonality)", xlabel="Month", ylabel="Page Views")

    fig.savefig("box_plot.png")
    return fig