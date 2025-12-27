from confluent_kafka import Producer
import logging
import sys
import json
import random

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    force=True,
    stream=sys.stdout,
)

logger = logging.getLogger(__name__)

BROKERS = "localhost:9082"

producer_config = {"bootstrap.servers": BROKERS}

producer = Producer(producer_config)

logger.info("Starting...")

value = {
    "url": "https://youtube.com",
    "start_date": "2024-01-01",
    "value": random.randint(0, 1000),
}

value_str = json.dumps(value)


def after_done(err, msg):
    if err:
        logger.info(f"Error: {err}")
    else:
        logger.info(f"Msg: {msg.value().decode()}")


producer.produce(topic="scrape", value=value_str, callback=after_done)

producer.flush()
