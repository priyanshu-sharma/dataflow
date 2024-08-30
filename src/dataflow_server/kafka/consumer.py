from confluent_kafka import Consumer, KafkaError
from hdfs import InsecureClient
import os

# Define the Kafka broker
broker = 'localhost:9092'  # Replace with your Kafka broker address

# Define the topic from which you want to consume messages
topic = 'test'  # Replace with your Kafka topic

# Define HDFS parameters
hdfs_host = 'http://localhost:9870'  # Replace with your HDFS Namenode address
hdfs_user = 'priyanshu'  # Replace with your HDFS user
hdfs_dir = '/user/hdfs/kafka_data'  # Directory in HDFS where data will be stored

# Create a Consumer instance
consumer = Consumer({
    'bootstrap.servers': broker,
    'group.id': 'my_consumer_group',  # Replace with your consumer group ID
    'auto.offset.reset': 'earliest'
})

# Create an HDFS client
hdfs_client = InsecureClient(hdfs_host, user=hdfs_user)

# Create the HDFS directory if it doesn't exist
hdfs_client.makedirs(hdfs_dir, permission=755)

# Subscribe to the topic
consumer.subscribe([topic])

try:
    while True:
        # Poll for a message
        msg = consumer.poll(timeout=1.0)
        
        if msg is None:
            continue
        
        if msg.error():
            if msg.error().code() == KafkaError._PARTITION_EOF:
                # End of partition event
                print(f"{msg.topic()} [{msg.partition()}] reached end at offset {msg.offset()}")
            else:
                # Error occurred
                print(f"Error: {msg.error()}")
                break
        else:
            # Process the message
            message = msg.value().decode('utf-8')
            print(f"Received message: {message} from {msg.topic()} [{msg.partition()}] at offset {msg.offset()}")

            # Define the HDFS file path
            hdfs_file_path = os.path.join(hdfs_dir, f"{msg.topic()}_{msg.partition()}.txt")

            # Check if the file exists; if not, create it
            if not hdfs_client.status(hdfs_file_path, strict=False):
                # Create the file with an initial empty write
                with hdfs_client.write(hdfs_file_path, encoding='utf-8') as writer:
                    writer.write('')

            # Append the message to the HDFS file
            with hdfs_client.write(hdfs_file_path, encoding='utf-8', append=True) as writer:
                writer.write(message + "\n")

except KeyboardInterrupt:
    pass

finally:
    # Close down consumer to commit final offsets
    consumer.close()
