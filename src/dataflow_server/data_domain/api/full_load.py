import os
import pandas as pd
from time import time
from data_domain.models import Tip, User, Business, Review


def tip_full_load():
    st = time()
    df = pd.read_csv('../../dataset/tip.csv')
    print(len(df), df.columns)
    data = df.to_dict('records')
    total_tip_rows = len(df) - 100
    tip_data = []
    for i in range(0, total_tip_rows):
        tip = Tip(
            user_id=data[i]['user_id'],
            business_id=data[i]['business_id'],
            text=data[i]['text'],
            tip_date=data[i]['date'],
            compliment_count=data[i]['compliment_count'],
        )
        tip_data.append(tip)
    Tip.objects.bulk_create(tip_data, batch_size=100000)
    et = time()
    print("Total time taken - ", et - st)
    os.system(
        f"sqoop import --connect jdbc:postgresql://localhost/dataflow --username postgres --password Password --table df_tip --target-dir /user/raw_data/tip --direct --fields-terminated-by '|' --input-fields-terminated-by ','"
    )
    os.system(f"hdfs dfs -cat /user/raw_data/tip/part-m-00000 | head -n 10")


def user_full_load():
    st = time()
    df = pd.read_csv('../../dataset/user.csv')
    print(len(df), df.columns)
    data = df.to_dict('records')
    total_user_rows = len(df) - 100
    user_data = []
    for i in range(0, total_user_rows):
        user = User(
            user_id=data[i]['user_id'],
            name=data[i]['name'],
            review_count=data[i]['review_count'],
            yelping_since=data[i]['yelping_since'],
            useful=data[i]['useful'],
            funny=data[i]['funny'],
            cool=data[i]['cool'],
            fans=data[i]['fans'],
            average_stars=data[i]['average_stars'],
            compliment_hot=data[i]['compliment_hot'],
            compliment_more=data[i]['compliment_more'],
            compliment_profile=data[i]['compliment_profile'],
            compliment_cute=data[i]['compliment_cute'],
            compliment_list=data[i]['compliment_list'],
            compliment_note=data[i]['compliment_note'],
            compliment_plain=data[i]['compliment_plain'],
            compliment_cool=data[i]['compliment_cool'],
            compliment_funny=data[i]['compliment_funny'],
            compliment_writer=data[i]['compliment_writer'],
            compliment_photos=data[i]['compliment_photos'],
        )
        user_data.append(user)
    User.objects.bulk_create(user_data, batch_size=100000)
    et = time()
    print("Total time taken - ", et - st)
    os.system(
        f"sqoop import --connect jdbc:postgresql://localhost/dataflow --username postgres --password Password --table df_user --target-dir /user/raw_data/user --direct --fields-terminated-by '|' --input-fields-terminated-by ','"
    )
    os.system(f"hdfs dfs -cat /user/raw_data/user/part-m-00000 | head -n 10")


def business_full_load():
    st = time()
    df = pd.read_csv('../../dataset/business.csv')
    print(len(df), df.columns)
    data = df.to_dict('records')
    total_business_rows = len(df) - 100
    business_data = []
    for i in range(0, total_business_rows):
        business = Business(
            business_id=data[i]['business_id'],
            name=data[i]['name'],
            address=data[i]['address'],
            city=data[i]['city'],
            state=data[i]['state'],
            postal_code=data[i]['postal_code'],
            latitude=data[i]['latitude'],
            longitude=data[i]['longitude'],
            stars=data[i]['stars'],
            review_count=data[i]['review_count'],
            is_open=data[i]['is_open'],
            categories=data[i]['categories'],
        )
        business_data.append(business)
    Business.objects.bulk_create(business_data, batch_size=100000)
    et = time()
    print("Total time taken - ", et - st)
    os.system(
        f"sqoop import --connect jdbc:postgresql://localhost/dataflow --username postgres --password Password --table df_business --target-dir /user/raw_data/business --direct --fields-terminated-by '|' --input-fields-terminated-by ','"
    )
    os.system(f"hdfs dfs -cat /user/raw_data/business/part-m-00000 | head -n 10")


def review_full_load():
    st = time()
    df = pd.read_csv('../../dataset/review.csv')
    print(len(df), df.columns)
    data = df.to_dict('records')
    total_review_rows = len(df) - 100
    review_data = []
    for i in range(0, total_review_rows):
        review = Review(
            review_id=data[i]['review_id'],
            user_id=data[i]['user_id'],
            business_id=data[i]['business_id'],
            stars=data[i]['stars'],
            useful=data[i]['useful'],
            funny=data[i]['funny'],
            cool=data[i]['cool'],
            text=data[i]['text'],
            review_date=data[i]['date'],
        )
        review_data.append(review)
    Review.objects.bulk_create(review_data, batch_size=699028)
    et = time()
    print("Total time taken - ", et - st)
    os.system(
        f"sqoop import --connect jdbc:postgresql://localhost/dataflow --username postgres --password Password --table df_review --target-dir /user/raw_data/review --direct --fields-terminated-by '|' --input-fields-terminated-by ','"
    )
    os.system(f"hdfs dfs -cat /user/raw_data/review/part-m-00000 | head -n 10")


def full_load():
    # tip_full_load()
    # user_full_load()
    # business_full_load()
    review_full_load()


full_load()
