import marimo

__generated_with = "0.26.0"
app = marimo.App()


@app.cell
def _():
    import marimo as mo
    import datetime

    # add all your imports here
    import pandas
    import numpy
    import seaborn

    # modify these
    AUTHOR = "Alice Bob"
    LOGIN = "c6012345"
    DATASET = "B"

    # DO NOT CHANGE
    DATASET_NAME = ["buildings", "production", "patients"][ord(DATASET) - 65]
    RAW_DATA_PATH = f"data/{DATASET_NAME}/data.csv"
    PROCESSED_DATA_PATH = f"data/{DATASET_NAME}/processed.pkl.gz"
    TODAY = datetime.datetime.now().isoformat()[:10]
    SEED = int(LOGIN[-5:])
    return (
        AUTHOR,
        DATASET,
        PROCESSED_DATA_PATH,
        RAW_DATA_PATH,
        TODAY,
        mo,
        pandas,
    )


@app.cell
def _(mo):
    def figure(number, plot, caption):
        caption = mo.md(f"**Figure {number}:** {caption}")
        return mo.vstack([plot, caption], align="center")

    return


@app.cell(hide_code=True)
def _(AUTHOR, DATASET, TODAY, mo):
    mo.md(rf"""
    <h1 style="text-align: center; font-variant: small-caps">[DSC8002] <strong>ML assignment ({DATASET})</strong><br><small>{AUTHOR}<br><small>{TODAY}</small></small></h1>
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 1. Exploration
    """)


@app.cell
def _(RAW_DATA_PATH, pandas):
    data = pandas.read_csv(RAW_DATA_PATH)
    return (data,)


@app.cell(hide_code=True)
def _():
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 2. Pre-processing
    """)


@app.cell
def _():
    return


@app.cell
def _(PROCESSED_DATA_PATH, data):
    data.to_pickle(PROCESSED_DATA_PATH)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 3. Classification
    """)


@app.cell
def _():
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 4. Clustering
    """)


@app.cell
def _():
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 5. Interpretation
    """)


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
