# Kafka Mini Project

A simple Kafka cluster setup with Python producers and consumers using Docker Compose.

## Architecture

- **3-node Kafka cluster** (kafka1, kafka2, kafka3) using KRaft mode
- **3 producer replicas** sending messages to `test-topic`
- **3 consumer replicas** consuming from `test-topic`
- **Kafka UI** for cluster monitoring (http://localhost:8080)

## Prerequisites

- Docker and Docker Compose
- Python 3.12 (for local development)

## Quick Start

1. **Start the Kafka cluster and services:**
   ```bash
   docker compose up -d
   ```

2. **View logs:**
   ```bash
   # All services
   docker compose logs -f
   
   # Specific service
   docker compose logs -f python-app-consumer-1
   ```

3. **Access Kafka UI:**
   - Open http://localhost:8080 in your browser

4. **Stop services:**
   ```bash
   docker compose down
   ```

## Local Development

1. **Install dependencies:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Run producer:**
   ```bash
   python producer.py
   ```

3. **Run consumer:**
   ```bash
   python consumer.py
   ```

## Configuration

### Kafka Cluster
- **Brokers:** `kafka1:9092`, `kafka2:9092`, `kafka3:9092`
- **Topic:** `test-topic`
- **Replication Factor:** 3
- **Min In-Sync Replicas:** 2

### Consumer Groups
- Each consumer replica uses a different group ID:
  - `demo-group-1` (consumer-1)
  - `demo-group-2` (consumer-2)
  - `demo-group-3` (consumer-3)

This means each consumer receives all messages independently.

## Services

| Service | Description | Ports |
|---------|-------------|-------|
| kafka1 | Kafka broker 1 | 9092, 9093 |
| kafka2 | Kafka broker 2 | 9094, 9095 |
| kafka3 | Kafka broker 3 | 9096, 9097 |
| kafka-ui | Web UI for Kafka | 8080 |
| python-app-producer-1/2/3 | Producer instances | - |
| python-app-consumer-1/2/3 | Consumer instances | - |

## Useful Commands

### List topics
```bash
docker exec -it kafka1 kafka-topics --list --bootstrap-server kafka1:9092
```

### Create a topic
```bash
docker exec -it kafka1 kafka-topics --create \
  --topic my-topic \
  --bootstrap-server kafka1:9092 \
  --partitions 3 \
  --replication-factor 3
```

### Consume messages (console)
```bash
docker exec -it kafka1 kafka-console-consumer \
  --bootstrap-server kafka1:9092 \
  --topic test-topic \
  --from-beginning
```

### Produce messages (console)
```bash
docker exec -it kafka1 kafka-console-producer \
  --bootstrap-server kafka1:9092 \
  --topic test-topic
```

## Project Structure

```
.
├── docker-compose.yml          # Docker Compose configuration (3-node cluster)
├── Dockerfile                  # Python app Docker image
├── producer.py                 # Kafka producer script
├── consumer.py                 # Kafka consumer script
├── requirements.txt            # Python dependencies
├── kafka1/2/3/                 # Kafka data directories
└── kafka-tutorial-simple/      # Simple single-node Kafka tutorial
    ├── docker-compose.yaml     # Single-node Kafka setup
    ├── producer.py             # Simple producer example
    └── consumer.py            # Simple consumer example
```

## Simple Tutorial (kafka-tutorial-simple)

A minimal single-node Kafka setup for learning and testing. This is a simpler alternative to the full cluster setup.

### Setup

1. **Navigate to the tutorial directory:**
   ```bash
   cd kafka-tutorial-simple
   ```

2. **Start Kafka:**
   ```bash
   docker compose up -d
   ```

3. **Run the producer:**
   ```bash
   python producer.py
   ```
   This sends a single message to the `scrape` topic.

4. **Run the consumer:**
   ```bash
   python consumer.py
   ```
   This consumes messages from the `scrape` topic.

### Configuration

- **Broker:** `localhost:9082`
- **Topic:** `scrape`
- **Consumer Group:** `demo-group`

### Differences from Main Setup

- Single Kafka node (simpler for learning)
- No Kafka UI
- No replicas
- Uses port `9082` instead of `9092`
- Topic name: `scrape` instead of `test-topic`

### Useful Commands

```bash
# List topics
docker exec -it kafka-tutorial-simple-kafka-1 \
  kafka-topics --list --bootstrap-server localhost:9092

# Consume messages from console
docker exec -it kafka-tutorial-simple-kafka-1 \
  kafka-console-consumer \
    --bootstrap-server localhost:9092 \
    --topic scrape \
    --from-beginning

# Produce messages from console
docker exec -it kafka-tutorial-simple-kafka-1 \
  kafka-console-producer \
    --bootstrap-server localhost:9092 \
    --topic scrape
```

## Notes

- Data is persisted in `kafka1/data`, `kafka2/data`, `kafka3/data` directories
- Consumer replicas use different group IDs, so they all receive all messages
- To share load between consumers, use the same `group.id` for all consumer instances
