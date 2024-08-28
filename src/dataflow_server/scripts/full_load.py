import os
import psycopg2
import pandas as pd
from time import time


def tip_full_load(conn):
    st = time()
    df = pd.read_csv('./scripts/dataset/full_tip.csv')
    df = df.drop('Unnamed: 0', axis=1)
    print(len(df), df.columns)
    data = df.to_dict('records')
    cursor = conn.cursor()
    for i in range(0, len(df), 181763):
        final_data = data[i : i + 181763]
        assert len(final_data) == 181763
        query = """
        INSERT INTO df_tip (install_ts, user_id, business_id, text, tip_date, compliment_count)
        VALUES (NOW(), %s, %s, %s, %s, %s)
        """
        for row in final_data:
            cursor.execute(query, tuple(row.values()))
        print("done")
        conn.commit()
    et = time()
    print("Total time taken - ", et - st)
    os.system(
        f"sqoop import --connect jdbc:postgresql://localhost/dataflow --username postgres --password Password --table df_tip --target-dir /user/raw_data/tip --direct --fields-terminated-by '|' --input-fields-terminated-by ','"
    )
    os.system(f"hdfs dfs -cat /user/raw_data/tip/part-m-00000 | head -n 10")


def user_full_load(conn):
    st = time()
    df = pd.read_csv('./scripts/dataset/full_user.csv')
    df = df.drop('Unnamed: 0', axis=1)
    df = df.drop('elite', axis=1)
    print(len(df), df.columns)
    data = df.to_dict('records')
    cursor = conn.cursor()
    for i in range(0, len(df), 252947):
        final_data = data[i : i + 252947]
        assert len(final_data) == 252947
        query = """
        INSERT INTO df_user (install_ts, user_id, name, review_count, yelping_since, useful, funny, cool, fans, average_stars, compliment_hot, compliment_more, compliment_profile, compliment_cute, compliment_list, compliment_note, compliment_plain, compliment_cool, compliment_funny, compliment_writer, compliment_photos)
        VALUES (NOW(), %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        for row in final_data:
            cursor.execute(query, tuple(row.values()))
        print("done")
        conn.commit()
    et = time()
    print("Total time taken - ", et - st)
    os.system(
        f"sqoop import --connect jdbc:postgresql://localhost/dataflow --username postgres --password Password --table df_user --target-dir /user/raw_data/user --direct --fields-terminated-by '|' --input-fields-terminated-by ','"
    )
    os.system(f"hdfs dfs -cat /user/raw_data/user/part-m-00000 | head -n 10")


def business_full_load(conn):
    st = time()
    df = pd.read_csv('./scripts/dataset/full_business.csv')
    df = df.drop('Unnamed: 0', axis=1)
    df = df.drop('hours', axis=1)
    print(len(df), df.columns)
    data = df.to_dict('records')
    cursor = conn.cursor()
    for i in range(0, len(df), 75123):
        final_data = data[i : i + 75123]
        assert len(final_data) == 75123
        query = """
        INSERT INTO df_business (install_ts, business_id, name, address, city, state, postal_code, latitude, longitude, stars, review_count, is_open, categories)
        VALUES (NOW(), %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        for row in final_data:
            cursor.execute(query, tuple(row.values()))
        print("done")
        conn.commit()
    et = time()
    print("Total time taken - ", et - st)
    os.system(
        f"sqoop import --connect jdbc:postgresql://localhost/dataflow --username postgres --password Password --table df_business --target-dir /user/raw_data/business --direct --fields-terminated-by '|' --input-fields-terminated-by ','"
    )
    os.system(f"hdfs dfs -cat /user/raw_data/business/part-m-00000 | head -n 10")


def review_full_load(conn):
    st = time()
    df = pd.read_csv('./scripts/dataset/full_review.csv')
    df = df.drop('Unnamed: 0', axis=1)
    print(len(df), df.columns)
    data = df.to_dict('records')
    cursor = conn.cursor()
    for i in range(0, len(df), 699018):
        final_data = data[i : i + 699018]
        assert len(final_data) == 699018
        query = """
        INSERT INTO df_review (install_ts, review_id, user_id, business_id, stars, useful, funny, cool, text, review_date)
        VALUES (NOW(), %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        for row in final_data:
            cursor.execute(query, tuple(row.values()))
        print("done")
        conn.commit()
    et = time()
    print("Total time taken - ", et - st)
    os.system(
        f"sqoop import --connect jdbc:postgresql://localhost/dataflow --username postgres --password Password --table df_review --target-dir /user/raw_data/review --direct --fields-terminated-by '|' --input-fields-terminated-by ','"
    )
    os.system(f"hdfs dfs -cat /user/raw_data/review/part-m-00000 | head -n 10")


def full_load():
    conn = psycopg2.connect(database="dataflow", user="postgres", host='localhost', password="Password", port=5432)
    tip_full_load(conn)
    user_full_load(conn)
    business_full_load(conn)
    review_full_load(conn)

