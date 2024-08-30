import json
import pandas as pd


def fetch_business():
    prefix = 'dataset/yelp_academic_dataset_'
    table = 'business.json'
    with open(prefix + table) as f:
        complete_business_data = []
        for s in f:
            try:
                data = json.loads(s)
                business_data = {
                    'business_id': data['business_id'],
                    'name': data['name'],
                    'address': data['address'],
                    'city': data['city'],
                    'state': data['state'],
                    'postal_code': data['postal_code'],
                    'latitude': data['latitude'],
                    'longitude': data['longitude'],
                    'stars': data['stars'],
                    'review_count': data['review_count'],
                    'is_open': data['is_open'],
                    # 'attributes': str(data['attributes']),
                    'categories': data['categories'],
                    'hours': data['hours'],
                }
                complete_business_data.append(business_data)
            except Exception as e:
                print(e)
    print(len(complete_business_data))
    df = pd.DataFrame(complete_business_data)
    print(len(df))
    df.to_csv("dataset/business.csv")


def fetch_checkin():
    prefix = 'dataset/yelp_academic_dataset_'
    table = 'checkin.json'
    with open(prefix + table) as f:
        complete_checkin_data = []
        for s in f:
            try:
                data = json.loads(s)
                checkin_data = {
                    'business_id': data['business_id'],
                    # We need to fix this data is comma separated business_id wise
                    'date': data['date'],
                }
                complete_checkin_data.append(checkin_data)
            except Exception as e:
                print(e)
    print(len(complete_checkin_data))
    df = pd.DataFrame(complete_checkin_data)
    print(len(df))
    df.to_csv("dataset/checkin.csv")


def fetch_review():
    prefix = 'dataset/yelp_academic_dataset_'
    table = 'review.json'
    with open(prefix + table) as f:
        complete_review_data = []
        for s in f:
            try:
                data = json.loads(s)
                review_data = {
                    'review_id': data['review_id'],
                    'user_id': data['user_id'],
                    'business_id': data['business_id'],
                    'stars': data['stars'],
                    'useful': data['useful'],
                    'funny': data['funny'],
                    'cool': data['cool'],
                    'text': data['text'],
                    'date': data['date'],
                }
                complete_review_data.append(review_data)
            except Exception as e:
                print(e)
    print(len(complete_review_data))
    df = pd.DataFrame(complete_review_data)
    print(len(df))
    df.to_csv("dataset/review.csv")


def fetch_tip():
    prefix = 'dataset/yelp_academic_dataset_'
    table = 'tip.json'
    with open(prefix + table) as f:
        complete_tip_data = []
        for s in f:
            try:
                data = json.loads(s)
                tip_data = {
                    'user_id': data['user_id'],
                    'business_id': data['business_id'],
                    'text': data['text'],
                    'date': data['date'],
                    'compliment_count': data['compliment_count'],
                }
                complete_tip_data.append(tip_data)
            except Exception as e:
                print(e)
    print(len(complete_tip_data))
    df = pd.DataFrame(complete_tip_data)
    print(len(df))
    df.to_csv("dataset/tip.csv")


def fetch_user():
    prefix = 'dataset/yelp_academic_dataset_'
    table = 'user.json'
    with open(prefix + table) as f:
        complete_user_data = []
        for s in f:
            try:
                data = json.loads(s)
                user_data = {
                    'user_id': data['user_id'],
                    'name': data['name'],
                    'review_count': data['review_count'],
                    'yelping_since': data['yelping_since'],
                    'useful': data['useful'],
                    'funny': data['funny'],
                    'cool': data['cool'],
                    'elite': data['elite'],
                    'fans': data['fans'],
                    'average_stars': data['average_stars'],
                    'compliment_hot': data['compliment_hot'],
                    'compliment_more': data['compliment_more'],
                    'compliment_profile': data['compliment_profile'],
                    'compliment_cute': data['compliment_cute'],
                    'compliment_list': data['compliment_list'],
                    'compliment_note': data['compliment_note'],
                    'compliment_plain': data['compliment_plain'],
                    'compliment_cool': data['compliment_cool'],
                    'compliment_funny': data['compliment_funny'],
                    'compliment_writer': data['compliment_writer'],
                    'compliment_photos': data['compliment_photos'],
                }
                complete_user_data.append(user_data)
            except Exception as e:
                print(e)
    print(len(complete_user_data))
    df = pd.DataFrame(complete_user_data)
    print(len(df))
    df.to_csv("dataset/user.csv")


def data_sourcing():
    fetch_business()
    fetch_checkin()
    fetch_review()
    fetch_tip()
    fetch_user()


# data_sourcing()
