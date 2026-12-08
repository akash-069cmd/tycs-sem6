import numpy as np
from pandas import DataFrame

df = DataFrame(
    {
        "id": [100, 101, 102, 103, 104, 105, 106],
        "A": [1, 2, 3, 4, 5, 6, np.nan],
        "B": [45, 58, np.nan, 76, 92, 104, 116],
        "C": [1.2, 1.35, 1.5, np.nan, 1.75, 1.9, 2.0],
    }
)

def fill_missing_values(df: DataFrame):
    for col in df.select_dtypes(include=["int", "float"]):
        val = df[col].mean()
        df[col].fillna(val, inplace=True)
    return df


def drop_duplicates(df: DataFrame, column_name):
    df = df.drop_duplicates(subset=column_name)
    return df


def remove_outliers(df: DataFrame, column_list):
    for col in column_list:
        avg = df[col].mean()
        std = df[col].std()
        low = avg - 2 * std
        high = avg + 2 * std
        df = df[df[col].between(low, high, inclusive="both")]
    return df


df_processed = (
    df.pipe(fill_missing_values)
    .pipe(drop_duplicates, "id")
    .pipe(remove_outliers, ["A", "B"])
)

print(df_processed)