from confluent_kafka import Producer
import json
import time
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

BROKERS = "kafka1:9092,kafka2:9092,kafka3:9092"  # your 3-node cluster
TOPIC = "test-topic"

producer = Producer({"bootstrap.servers": BROKERS})

logger.info("Starting...")


def delivery_report(err, msg):
    if err:
        logger.info(f"Delivery failed: {err}")
    else:
        logger.info(f"Message delivered to {msg.topic()} [{msg.partition()}]")


for i in range(500):
    event = {"msg": f"hello {i}"}
    producer.produce(TOPIC, json.dumps(event), callback=delivery_report)
    producer.poll(0)
    time.sleep(1)

producer.flush()
