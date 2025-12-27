from confluent_kafka import Consumer
import json
import logging
import sys

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    force=True,
    stream=sys.stdout,
)

logger = logging.getLogger(__name__)
logger.info("Starting")

BROKERS = "kafka1:9092,kafka2:9092,kafka3:9092"
TOPIC = "test-topic"

consumer = Consumer(
    {
        "bootstrap.servers": BROKERS,
        "group.id": "demo-group",
        "auto.offset.reset": "earliest",
    }
)

consumer.subscribe([TOPIC])

try:
    while True:
        msg = consumer.poll(1.0)
        if msg is None:
            continue
        if msg.error():
            logger.info("Consumer error:", msg.error())
            continue
        logger.info(str(msg.value().decode()))
        logger.info(f"Received: {json.loads(msg.value().decode())}")
except KeyboardInterrupt:
    print("Exiting...")
finally:
    consumer.close()
