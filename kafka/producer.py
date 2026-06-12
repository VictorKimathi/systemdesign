

import json
import uuid


from confluent_kafka import Producer


producer = Producer({
    'bootstrap.servers': 'localhost:9092'   
})


# we are telling it where kafak  is accsible 




order  = {
    "order_id": str(uuid.uuid4()),
    "product_id": str(uuid.uuid4()),
    "user_name": "victor codes",
    "quantity": 2,
    "item": "chickern sandwich",
}


# conversion of dictionary to  json
value = json.dumps(order).encode('utf-8')



def delivery_report(err, msg):
    if err is not None:
        print(f'Message delivery failed: {err}')
    else:
        print(f'Message delivered to {msg.topic()} [{msg.partition()}] at offset {msg.offset()}')
        print(f'Message value: {msg.value().decode("utf-8")}')

      

producer.produce(
    topic='orders', 
    value=value,
    callback=delivery_report)
# crete topic called orders if not exist else save it in topic called orders 


  
producer.flush()  # Ensure all messages are sent before exiting

# callback to track if message was delivered t oakfak or not 
