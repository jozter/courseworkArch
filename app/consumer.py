import json
import time
import pika
from .settings import settings

def main():
    # Подождём брокер, если он ещё не поднялся
    time.sleep(3)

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
    channel.queue_declare(queue=settings.rabbit_queue, durable=True)

    def on_message(ch, method, properties, body: bytes):
        try:
            event = json.loads(body.decode("utf-8"))
            print(f"[consumer] got event: {event}", flush=True)
            # Здесь может быть любая обработка (логирование/имитация уведомления и т.д.)
            ch.basic_ack(delivery_tag=method.delivery_tag)
        except Exception as e:
            print(f"[consumer] error: {e}", flush=True)
            # можно не ack-ать, чтобы сообщение вернулось в очередь
            ch.basic_nack(delivery_tag=method.delivery_tag, requeue=True)

    channel.basic_qos(prefetch_count=10)
    channel.basic_consume(queue=settings.rabbit_queue, on_message_callback=on_message)

    print("[consumer] started, waiting for messages...", flush=True)
    channel.start_consuming()

if __name__ == "__main__":
    main()
