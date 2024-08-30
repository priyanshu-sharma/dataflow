import os
import json
import psycopg2
import pandas as pd
from confluent_kafka import Producer

broker = 'localhost:9092'
topic = 'tableevents'
producer = Producer({'bootstrap.servers': broker})

def delivery_report(err, msg):
    if err is not None:
        print(f"Message delivery failed: {err}")
    else:
        print(f"Message delivered to {msg.topic()} [{msg.partition()}]")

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


def incre_producer():
    from data_domain.models import Tip, User, Business, Review

    tdf, udf, bdf, rdf = get_dfs()
    assert len(tdf) == len(udf) == len(bdf) == len(rdf) == 100
    for i in range(0, 100):
        tip = Tip.create(
            tdf[i]['user_id'], tdf[i]['business_id'], tdf[i]['text'], tdf[i]['date'], tdf[i]['compliment_count']
        )
        message = {
            'key': 'tip',
            'value': f'{tip.id}|{tip.install_ts}|{tip.user_id}|{tip.business_id}|{tip.text}|{tip.tip_date}|{tip.compliment_count}'
        }
        print(message)
        json_string = json.dumps(message)
        producer.produce(topic, json_string, callback=delivery_report)

        user = User.create(
            udf[i]['user_id'],
            udf[i]['name'],
            udf[i]['review_count'],
            udf[i]['yelping_since'],
            udf[i]['useful'],
            udf[i]['funny'],
            udf[i]['cool'],
            udf[i]['fans'],
            udf[i]['average_stars'],
            udf[i]['compliment_hot'],
            udf[i]['compliment_more'],
            udf[i]['compliment_profile'],
            udf[i]['compliment_cute'],
            udf[i]['compliment_list'],
            udf[i]['compliment_note'],
            udf[i]['compliment_plain'],
            udf[i]['compliment_cool'],
            udf[i]['compliment_funny'],
            udf[i]['compliment_writer'],
            udf[i]['compliment_photos'],
        )
        message = {
            'key': 'user',
            'value': f'{user.id}|{user.install_ts}|{user.user_id}|{user.name}|{user.review_count}|{user.yelping_since}|{user.useful}|{user.funny}|{user.cool}|{user.fans}|{user.average_stars}|{user.compliment_hot}|{user.compliment_more}|{user.compliment_profile}|{user.compliment_cute}|{user.compliment_list}|{user.compliment_note}|{user.compliment_plain}|{user.compliment_cool}|{user.compliment_funny}|{user.compliment_writer}|{user.compliment_photos}'
        }
        print(message)
        json_string = json.dumps(message)
        producer.produce(topic, json_string, callback=delivery_report)

        business = Business.create(
            bdf[i]['business_id'],
            bdf[i]['name'],
            bdf[i]['address'],
            bdf[i]['city'],
            bdf[i]['state'],
            bdf[i]['postal_code'],
            bdf[i]['latitude'],
            bdf[i]['longitude'],
            bdf[i]['stars'],
            bdf[i]['review_count'],
            bdf[i]['is_open'],
            bdf[i]['categories'],
        )
        message = {
            'key': 'business',
            'value': f'{business.id}|{business.install_ts}|{business.business_id}|{business.name}|{business.address}|{business.city}|{business.state}|{business.postal_code}|{business.latitude}|{business.longitude}|{business.stars}|{business.review_count}|{business.is_open}|{business.categories}'
        }
        print(message)
        json_string = json.dumps(message)
        producer.produce(topic, json_string, callback=delivery_report)

        review = Review.create(
            rdf[i]['review_id'],
            rdf[i]['user_id'],
            rdf[i]['business_id'],
            rdf[i]['stars'],
            rdf[i]['useful'],
            rdf[i]['funny'],
            rdf[i]['cool'],
            rdf[i]['text'],
            rdf[i]['date'],
        )
        message = {
            'key': 'review',
            'value': f'{review.id}|{review.install_ts}|{review.review_id}|{review.user_id}|{review.business_id}|{review.stars}|{review.useful}|{review.funny}|{review.cool}|{review.text}|{review.review_date}'
        }
        print(message)
        json_string = json.dumps(message)
        producer.produce(topic, json_string, callback=delivery_report)

incre_producer()
producer.flush()