# consumer.py

import threading

import pika

QUEUE_NAME = "mailbox"


def callback(channel, method, properties, body):
    message = body.decode("utf-8")
    print(f"Got message: {message}")


with pika.Connection(pika.ConnectionParameters()) as connection:
    channel = connection.channel()
    channel.queue_declare(queue=QUEUE_NAME, durable=True)
    channel.basic_consume(
        queue=QUEUE_NAME, auto_ack=True, on_message_callback=callback
    )
    threading.Event().wait()
