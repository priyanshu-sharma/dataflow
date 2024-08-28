import pandas as pd


def divide_dataset():
    tables = ['tip', 'user', 'business', 'review']
    for table in tables:
        df = pd.read_csv('../../dataset/{}.csv'.format(table))
        df = df.drop('id', axis=1)
        print(len(df), df.columns)
        data = df.to_dict('records')
        incremental, full = data[:100], data[100:]
        print(len(data), len(incremental), len(full))
        print(incremental[0], incremental[-1], full[0], full[-1])
        incremental_df = pd.DataFrame(incremental)
        print(incremental_df.head(5), len(incremental_df), incremental_df.columns)
        incremental_df.to_csv('./scripts/dataset/incremental_{}.csv'.format(table))
        full_df = pd.DataFrame(full)
        print(full_df.head(5), len(full_df), full_df.columns)
        full_df.to_csv('./scripts/dataset/full_{}.csv'.format(table))
