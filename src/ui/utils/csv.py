import pandas as pd


def read_csvs(csv, headers):
    df = pd.read_csv(
        '/home/priyanshu/dataflow/output/' + csv + '/000000_0', delimiter='|', header=None, names=headers, engine='pyarrow'
    )
    return df
