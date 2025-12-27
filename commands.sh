kafka-console-consumer --bootstrap-server localhost:9092 --topic scrape --from-beginning
kafka-topics --bootstrap-server localhost:9092 --list

docker exec -it kafka-tutorial-kafka-1 \
 kafka-topics \
    --list \
    --bootstrap-server localhost:9092

docker exec -it kafka-tutorial-kafka-1 \
 kafka-console-consumer \
    --bootstrap-server localhost:9092 \
    --topic scrape --from-beginning