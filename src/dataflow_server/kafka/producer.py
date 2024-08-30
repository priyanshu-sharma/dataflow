from confluent_kafka import Producer

# Define the Kafka broker
broker = 'localhost:9092'  # Replace with your Kafka broker address

# Define the topic to which you want to send the message
topic = 'test'  # Replace with your Kafka topic

# Create a Producer instance
producer = Producer({'bootstrap.servers': broker})

# Define a callback function for delivery reports (optional)
def delivery_report(err, msg):
    if err is not None:
        print(f"Message delivery failed: {err}")
    else:
        print(f"Message delivered to {msg.topic()} [{msg.partition()}]")

# Send a message to the topic
message = 'Hello New World'
producer.produce(topic, message.encode('utf-8'), callback=delivery_report)

# Wait for any outstanding messages to be delivered and delivery reports to be received
producer.flush()
