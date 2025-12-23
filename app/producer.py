import json
import pika
from .settings import settings

def publish_event(event: dict) -> None:
    credentials = pika.PlainCredentials(settings.rabbit_user, settings.rabbit_pass)
    params = pika.ConnectionParameters(
        host=settings.rabbit_host,
        port=settings.rabbit_port,
        credentials=credentials,
        heartbeat=30,
        blocked_connection_timeout=30,
    )

    connection = pika.BlockingConnection(params)
    channel = connection.channel()

    # очередь (простая, durable чтобы не терялась при перезапуске брокера)
    channel.queue_declare(queue=settings.rabbit_queue, durable=True)

    body = json.dumps(event, ensure_ascii=False).encode("utf-8")
    channel.basic_publish(
        exchange="",
        routing_key=settings.rabbit_queue,
        body=body,
        properties=pika.BasicProperties(delivery_mode=2),  # persistent
    )

    connection.close()
