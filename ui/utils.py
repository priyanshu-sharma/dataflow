import pandas as pd


def read_csvs(csv, headers):
    df = pd.read_csv(
        '/home/priyanshu/dataflow/results/' + csv + '/000000_0', sep='|', header=None, names=headers, low_memory=False
    )
    return df
