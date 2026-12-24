# producer.py

import pika

QUEUE_NAME = "mailbox"

with pika.Connection(pika.ConnectionParameters()) as connection:
    channel = connection.channel()
    channel.queue_declare(queue=QUEUE_NAME, durable=True)
    while True:
        message = input("Message: ")
        channel.basic_publish(
            exchange="", routing_key=QUEUE_NAME, body=message.encode("utf-8")
        )
