


import json

from confluent_kafka import Consumer, KafkaError

consumer = Consumer({
    'bootstrap.servers': 'localhost:9092',
    'group.id': 'order-tracker',
    'auto.offset.reset': 'earliest'
    # tells kafak container what to do if it can not ifnd where it last left off in the topic, in this case it will start from the earliest message


})


consumer.subscribe(['orders'])  # subscribe to the topic called orders
print("Consumer is listening for messages on the 'orders' topic...")
while True:
    msg = consumer.poll(1.0)  # Poll for messages with a timeout of 1 second

    if msg is None:
        continue  # No message received, continue polling
    if msg.error():
        if msg.error().code() == KafkaError._PARTITION_EOF:
            print(f'End of partition reached {msg.topic()} [{msg.partition()}]')
        else:
            print(f'Error while consuming message: {msg.error()}')
        continue

    # If we get here, we have a valid message
    value = msg.value().decode('utf-8')
    order = json.loads(value)  # Convert JSON string back to dictionary

    print(f'Received order: {order} from topic: {msg.topic()}')
    print(f'Received message: {msg.value().decode("utf-8")} from topic: {msg.topic()}')


