import psycopg2
import pandas as pd
from time import time


def execute_queries(conn, sql):
    cursor = conn.cursor()
    cursor.execute(sql)
    conn.commit()


def insert_tip_data(conn):
    cursor = conn.cursor()
    df = pd.read_csv('dataset/tip.csv')
    print(len(df), df.columns)
    data = df.to_dict('records')
    for i in range(0, len(df), 181783):
        final_data = data[i : i + 181783]
        assert len(final_data) == 181783
        query = """
        INSERT INTO df_tip (id, install_ts, user_id, business_id, text, date, compliment_count)
        VALUES (%s, NOW(), %s, %s, %s, %s, %s)
        """
        for row in final_data:
            cursor.execute(query, tuple(row.values()))
        print("done")
        conn.commit()


def create_tip(conn):
    tip_creation = """
    CREATE TABLE df_tip (
        id INTEGER,
        install_ts TIMESTAMP,
        user_id VARCHAR(22),
        business_id VARCHAR(22),
        text TEXT,
        date TIMESTAMP,
        compliment_count INTEGER
    );"""
    execute_queries(conn, tip_creation)
    st = time()
    insert_tip_data(conn)
    et = time()
    print("Total time taken - ", et - st)


def insert_user_data(conn):
    cursor = conn.cursor()
    df = pd.read_csv('dataset/user.csv')
    df = df.drop('elite', axis=1)
    print(len(df), df.columns)
    data = df.to_dict('records')
    for i in range(0, len(df), 126486):
        final_data = data[i : i + 126486]
        assert len(final_data) == 126486
        query = """
        INSERT INTO df_user (id, install_ts, user_id, name, review_count, yelping_since, useful, funny, cool, fans, average_stars, compliment_hot, compliment_more, compliment_profile, compliment_cute, compliment_list, compliment_note, compliment_plain, compliment_cool, compliment_funny, compliment_writer, compliment_photos)
        VALUES (%s, NOW(), %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        for row in final_data:
            cursor.execute(query, tuple(row.values()))
        print("done")
        conn.commit()


def create_user(conn):
    user_creation = """
    CREATE TABLE df_user (
        id INTEGER,
        install_ts TIMESTAMP,
        user_id VARCHAR(22),
        name VARCHAR(50),
        review_count INTEGER,
        yelping_since TIMESTAMP,
        useful INTEGER,
        funny INTEGER,
        cool INTEGER,
        fans INTEGER,
        average_stars FLOAT,
        compliment_hot INTEGER,
        compliment_more INTEGER,
        compliment_profile INTEGER,
        compliment_cute INTEGER,
        compliment_list INTEGER,
        compliment_note INTEGER,
        compliment_plain INTEGER,
        compliment_cool INTEGER,
        compliment_funny INTEGER,
        compliment_writer INTEGER,
        compliment_photos INTEGER
    );
    """
    execute_queries(conn, user_creation)
    st = time()
    insert_user_data(conn)
    et = time()
    print("Total time taken - ", et - st)


def insert_business_data(conn):
    cursor = conn.cursor()
    df = pd.read_csv('dataset/business.csv')
    df = df.drop('hours', axis=1)
    print(len(df), df.columns)
    data = df.to_dict('records')
    for i in range(0, len(df), 75173):
        final_data = data[i : i + 75173]
        assert len(final_data) == 75173
        query = """
        INSERT INTO df_business (id, install_ts, business_id, name, address, city, state, postal_code, latitude, longitude, stars, review_count, is_open, categories)
        VALUES (%s, NOW(), %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        for row in final_data:
            cursor.execute(query, tuple(row.values()))
        print("done")
        conn.commit()


def create_business(conn):
    business_creation = """
    CREATE TABLE df_business (
        id INTEGER,
        install_ts TIMESTAMP,
        business_id VARCHAR(22),
        name TEXT,
        address TEXT,
        city TEXT,
        state VARCHAR(10),
        postal_code VARCHAR(10),
        latitude DOUBLE PRECISION,
        longitude DOUBLE PRECISION,
        stars FLOAT,
        review_count INTEGER,
        is_open INTEGER,
        categories TEXT
    );
    """
    execute_queries(conn, business_creation)
    st = time()
    insert_business_data(conn)
    et = time()
    print("Total time taken - ", et - st)


def insert_review_data(conn):
    cursor = conn.cursor()
    df = pd.read_csv('dataset/review.csv')
    print(len(df), df.columns)
    data = df.to_dict('records')
    for i in range(0, len(df), 699028):
        final_data = data[i : i + 699028]
        assert len(final_data) == 699028
        query = """
        INSERT INTO df_review (id, install_ts, review_id, user_id, business_id, stars, useful, funny, cool, text, date)
        VALUES (%s, NOW(), %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        for row in final_data:
            cursor.execute(query, tuple(row.values()))
        print("done")
        conn.commit()


def create_review(conn):
    review_creation = """
    CREATE TABLE df_review (
        id INTEGER,
        install_ts TIMESTAMP,
        review_id VARCHAR(22),
        user_id VARCHAR(22),
        business_id VARCHAR(22),
        stars FLOAT,
        useful INTEGER,
        funny INTEGER,
        cool INTEGER,
        text TEXT,
        date TIMESTAMP
    );
    """
    execute_queries(conn, review_creation)
    st = time()
    insert_review_data(conn)
    et = time()
    print("Total time taken - ", et - st)


def data_insertion():
    conn = psycopg2.connect(database="dataflow", user="postgres", host='localhost', password="Password", port=5432)
    create_tip(conn)
    create_user(conn)
    create_business(conn)
    # create_review(conn)


data_insertion()
