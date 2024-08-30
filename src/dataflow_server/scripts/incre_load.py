import os
import psycopg2
import pandas as pd


def get_dfs():
    dfs = []
    tables = ['tip', 'user', 'business', 'review']
    for table in tables:
        df = pd.read_csv('./scripts/dataset/incremental_{}.csv'.format(table))
        df = df.drop('Unnamed: 0', axis=1)
        if table == 'user':
            df = df.drop('elite', axis=1)

        if table == 'business':
            df = df.drop('hours', axis=1)

        print(len(df), df.columns)
        data = df.to_dict('records')
        print(len(data))
        dfs.append(data)
    assert len(dfs) == 4
    return dfs[0], dfs[1], dfs[2], dfs[3]


def incre_load():
    from data_domain.models import Tip, User, Business, Review

    tdf, udf, bdf, rdf = get_dfs()
    assert len(tdf) == len(udf) == len(bdf) == len(rdf) == 100
    for i in range(0, 4):
        tip = Tip.create(
            tdf[i]['user_id'], tdf[i]['business_id'], tdf[i]['text'], tdf[i]['date'], tdf[i]['compliment_count']
        )
        tip_id = tip.id - 1
        print(tip_id, tip.id)
        os.system(
            f"sqoop import --connect jdbc:postgresql://localhost/dataflow --username postgres --password Password --table df_tip --target-dir /user/raw_data/tip --fields-terminated-by '|' --input-fields-terminated-by ','  --check-column id --incremental append --last-value {tip_id} --direct"
        )

        # user = User.create(
        #     udf[i]['user_id'],
        #     udf[i]['name'],
        #     udf[i]['review_count'],
        #     udf[i]['yelping_since'],
        #     udf[i]['useful'],
        #     udf[i]['funny'],
        #     udf[i]['cool'],
        #     udf[i]['fans'],
        #     udf[i]['average_stars'],
        #     udf[i]['compliment_hot'],
        #     udf[i]['compliment_more'],
        #     udf[i]['compliment_profile'],
        #     udf[i]['compliment_cute'],
        #     udf[i]['compliment_list'],
        #     udf[i]['compliment_note'],
        #     udf[i]['compliment_plain'],
        #     udf[i]['compliment_cool'],
        #     udf[i]['compliment_funny'],
        #     udf[i]['compliment_writer'],
        #     udf[i]['compliment_photos'],
        # )
        # user_id = user.id - 1
        # print(user_id, user.id)
        # os.system(
        #     f"sqoop import --connect jdbc:postgresql://localhost/dataflow --username postgres --password Password --table df_user --target-dir /user/raw_data/user --fields-terminated-by '|' --input-fields-terminated-by ','  --check-column id --incremental append --last-value {user_id} --direct"
        # )

        # business = Business.create(
        #     bdf[i]['business_id'],
        #     bdf[i]['name'],
        #     bdf[i]['address'],
        #     bdf[i]['city'],
        #     bdf[i]['state'],
        #     bdf[i]['postal_code'],
        #     bdf[i]['latitude'],
        #     bdf[i]['longitude'],
        #     bdf[i]['stars'],
        #     bdf[i]['review_count'],
        #     bdf[i]['is_open'],
        #     bdf[i]['categories'],
        # )
        # business_id = business.id - 1
        # print(business_id, business.id)
        # os.system(
        #     f"sqoop import --connect jdbc:postgresql://localhost/dataflow --username postgres --password Password --table df_business --target-dir /user/raw_data/business --fields-terminated-by '|' --input-fields-terminated-by ','  --check-column id --incremental append --last-value {business_id} --direct"
        # )

        # review = Review.create(
        #     rdf[i]['review_id'],
        #     rdf[i]['user_id'],
        #     rdf[i]['business_id'],
        #     rdf[i]['stars'],
        #     rdf[i]['useful'],
        #     rdf[i]['funny'],
        #     rdf[i]['cool'],
        #     rdf[i]['text'],
        #     rdf[i]['date'],
        # )
        # review_id = review.id - 1
        # print(review_id, review.id)
        # os.system(
        #     f"sqoop import --connect jdbc:postgresql://localhost/dataflow --username postgres --password Password --table df_review --target-dir /user/raw_data/review --fields-terminated-by '|' --input-fields-terminated-by ','  --check-column id --incremental append --last-value {review_id} --direct"
        # )
