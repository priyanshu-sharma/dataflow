from confluent_kafka import Consumer, KafkaError
from hdfs import InsecureClient
import os
import json

broker = 'localhost:9092'
topic = 'tableevents'
hdfs_host = 'http://localhost:9870'
hdfs_user = 'priyanshu'
tip_hdfs_dir = '/user/raw_data/tip'
business_hdfs_dir = '/user/raw_data/business'
user_hdfs_dir = '/user/raw_data/user'
review_hdfs_dir = '/user/raw_data/review'

consumer = Consumer({
    'bootstrap.servers': broker,
    'group.id': 'my_consumer_group',
    'auto.offset.reset': 'earliest'
})

hdfs_client = InsecureClient(hdfs_host, user=hdfs_user)
hdfs_client.makedirs(tip_hdfs_dir, permission=755)
hdfs_client.makedirs(user_hdfs_dir, permission=755)
hdfs_client.makedirs(business_hdfs_dir, permission=755)
hdfs_client.makedirs(review_hdfs_dir, permission=755)

consumer.subscribe([topic])

try:
    while True:
        msg = consumer.poll(timeout=1.0)
        if msg is None:
            continue
        if msg.error():
            if msg.error().code() == KafkaError._PARTITION_EOF:
                print(f"{msg.topic()} [{msg.partition()}] reached end at offset {msg.offset()}")
            else:
                print(f"Error: {msg.error()}")
                break
        else:
            message = msg.value()
            print(f"Received message: {message} from {msg.topic()} [{msg.partition()}] at offset {msg.offset()}")
            message = json.loads(message)
            print(message, message['key'], message['value'])
            
            if message['key'] == 'tip':
                hdfs_file_path = os.path.join(tip_hdfs_dir, "part-m-00000")
            elif message['key'] == 'user':
                hdfs_file_path = os.path.join(user_hdfs_dir, "part-m-00000")
            elif message['key'] == 'review':
                hdfs_file_path = os.path.join(review_hdfs_dir, "part-m-00000")
            elif message['key'] == 'business':
                hdfs_file_path = os.path.join(business_hdfs_dir, "part-m-00000")
            else:
                raise NotImplementedError
            with hdfs_client.write(hdfs_file_path, encoding='utf-8', append=True) as writer:
                writer.write(message['value'] + "\n")

except KeyboardInterrupt:
    pass

finally:
    consumer.close()
