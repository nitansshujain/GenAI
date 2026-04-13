"""
📬 KAFKA IN PYTHON
==================

For Java developers with Kafka experience (like your AT&T project).
Same concepts, different syntax.
"""

print("=" * 70)
print("📬 KAFKA IN PYTHON (vs Java)")
print("=" * 70)

# =============================================================================
# 1. YOUR KAFKA SKILLS TRANSFER
# =============================================================================

TRANSFER = """
================================================================================
YOUR KAFKA SKILLS (100% TRANSFERABLE)
================================================================================

From your resume: "Enhanced multiple Java microservices on Apache Camel"
                  "Apache Kafka for Beginners v3 certification"

CONCEPTS (Same in Python):
✅ Topics and partitions
✅ Consumer groups
✅ Offset management
✅ At-least-once / exactly-once semantics
✅ Key-based partitioning
✅ Producer acknowledgments
✅ Consumer rebalancing
✅ Serialization/deserialization

INFRASTRUCTURE (Identical):
✅ Kafka brokers
✅ Zookeeper / KRaft
✅ Schema Registry
✅ Kafka Connect
✅ Monitoring (Prometheus, Grafana)
"""
print(TRANSFER)

# =============================================================================
# 2. JAVA vs PYTHON COMPARISON
# =============================================================================

print("\n" + "=" * 70)
print("2. JAVA vs PYTHON KAFKA CODE")
print("=" * 70)

COMPARISON = """
┌─────────────────────────────────────┬─────────────────────────────────────┐
│         JAVA (Spring Kafka)         │    PYTHON (confluent-kafka)         │
├─────────────────────────────────────┼─────────────────────────────────────┤
│ // Producer                         │ # Producer                          │
│ @Autowired                          │ from confluent_kafka import Producer│
│ KafkaTemplate<String, String>       │                                     │
│     template;                       │ producer = Producer({               │
│                                     │     'bootstrap.servers': 'localhost'│
│ template.send("topic", key, value); │ })                                  │
│                                     │                                     │
│                                     │ producer.produce(                   │
│                                     │     'topic',                        │
│                                     │     key=key,                        │
│                                     │     value=value                     │
│                                     │ )                                   │
│                                     │ producer.flush()                    │
├─────────────────────────────────────┼─────────────────────────────────────┤
│ // Consumer                         │ # Consumer                          │
│ @KafkaListener(topics="events",     │ from confluent_kafka import Consumer│
│     groupId="my-group")             │                                     │
│ public void handle(String message) {│ consumer = Consumer({               │
│     process(message);               │     'bootstrap.servers': 'localhost'│
│ }                                   │     'group.id': 'my-group',         │
│                                     │     'auto.offset.reset': 'earliest' │
│                                     │ })                                  │
│                                     │                                     │
│                                     │ consumer.subscribe(['events'])      │
│                                     │ while True:                         │
│                                     │     msg = consumer.poll(1.0)        │
│                                     │     if msg:                         │
│                                     │         process(msg.value())        │
└─────────────────────────────────────┴─────────────────────────────────────┘
"""
print(COMPARISON)

# =============================================================================
# 3. PRODUCER EXAMPLES
# =============================================================================

print("\n" + "=" * 70)
print("3. KAFKA PRODUCER IN PYTHON")
print("=" * 70)

PRODUCER_CODE = '''
# =================== confluent-kafka (Official, High Performance) ===================
from confluent_kafka import Producer
import json

# Configuration (like application.yml in Spring)
config = {
    'bootstrap.servers': 'localhost:9092',
    'client.id': 'my-producer',
    'acks': 'all',                    # Like ProducerConfig.ACKS_CONFIG
    'retries': 3,                     # Retry on failure
    'linger.ms': 5,                   # Batch messages
}

producer = Producer(config)

def delivery_callback(err, msg):
    """Callback when message is delivered (like ListenableFuture in Spring)."""
    if err:
        print(f'Delivery failed: {err}')
    else:
        print(f'Delivered to {msg.topic()} [{msg.partition()}] @ {msg.offset()}')

# Send message
def send_event(topic: str, key: str, value: dict):
    """Send event to Kafka."""
    producer.produce(
        topic=topic,
        key=key.encode('utf-8'),
        value=json.dumps(value).encode('utf-8'),
        callback=delivery_callback
    )
    producer.poll(0)  # Trigger callbacks

# Usage
send_event(
    topic='user-events',
    key='user-123',
    value={'action': 'signup', 'user_id': '123'}
)

# Flush before exit (important!)
producer.flush()

# =================== aiokafka (Async, Perfect for FastAPI) ===================
from aiokafka import AIOKafkaProducer
import asyncio
import json

async def create_async_producer():
    producer = AIOKafkaProducer(
        bootstrap_servers='localhost:9092',
        value_serializer=lambda v: json.dumps(v).encode('utf-8'),
        key_serializer=lambda k: k.encode('utf-8') if k else None
    )
    await producer.start()
    return producer

async def send_async(topic: str, key: str, value: dict):
    producer = await create_async_producer()
    try:
        await producer.send_and_wait(topic, value=value, key=key)
    finally:
        await producer.stop()

# In FastAPI endpoint
from fastapi import FastAPI

app = FastAPI()
producer = None

@app.on_event("startup")
async def startup():
    global producer
    producer = await create_async_producer()

@app.post("/events")
async def create_event(event: dict):
    await producer.send_and_wait('events', value=event)
    return {"status": "sent"}
'''
print(PRODUCER_CODE)

# =============================================================================
# 4. CONSUMER EXAMPLES
# =============================================================================

print("\n" + "=" * 70)
print("4. KAFKA CONSUMER IN PYTHON")
print("=" * 70)

CONSUMER_CODE = '''
# =================== confluent-kafka Consumer ===================
from confluent_kafka import Consumer, KafkaError
import json

config = {
    'bootstrap.servers': 'localhost:9092',
    'group.id': 'my-consumer-group',
    'auto.offset.reset': 'earliest',   # Like earliest/latest in Spring
    'enable.auto.commit': True,
    'auto.commit.interval.ms': 5000,
}

consumer = Consumer(config)
consumer.subscribe(['user-events', 'order-events'])  # Multiple topics

def process_message(msg):
    """Process received message (like @KafkaListener method)."""
    topic = msg.topic()
    key = msg.key().decode('utf-8') if msg.key() else None
    value = json.loads(msg.value().decode('utf-8'))
    
    print(f"Received: topic={topic}, key={key}, value={value}")
    
    # Your business logic here
    if topic == 'user-events':
        handle_user_event(value)
    elif topic == 'order-events':
        handle_order_event(value)

# Polling loop (like Spring's container)
try:
    while True:
        msg = consumer.poll(1.0)  # Timeout in seconds
        
        if msg is None:
            continue
        
        if msg.error():
            if msg.error().code() == KafkaError._PARTITION_EOF:
                continue
            print(f"Error: {msg.error()}")
            continue
        
        process_message(msg)
        
except KeyboardInterrupt:
    pass
finally:
    consumer.close()

# =================== aiokafka Consumer (Async) ===================
from aiokafka import AIOKafkaConsumer
import asyncio

async def consume():
    consumer = AIOKafkaConsumer(
        'user-events',
        bootstrap_servers='localhost:9092',
        group_id='my-group',
        auto_offset_reset='earliest',
        value_deserializer=lambda m: json.loads(m.decode('utf-8'))
    )
    
    await consumer.start()
    try:
        async for msg in consumer:
            print(f"Received: {msg.value}")
            await process_async(msg.value)
    finally:
        await consumer.stop()

# =================== Consumer with Manual Commit ===================
config = {
    'bootstrap.servers': 'localhost:9092',
    'group.id': 'my-group',
    'enable.auto.commit': False,  # Manual commit
}

consumer = Consumer(config)
consumer.subscribe(['events'])

while True:
    msg = consumer.poll(1.0)
    if msg:
        try:
            process_message(msg)
            # Commit only after successful processing
            consumer.commit(asynchronous=False)
        except Exception as e:
            print(f"Processing failed: {e}")
            # Message will be redelivered
'''
print(CONSUMER_CODE)

# =============================================================================
# 5. AVRO/SCHEMA REGISTRY
# =============================================================================

print("\n" + "=" * 70)
print("5. AVRO/SCHEMA REGISTRY")
print("=" * 70)

AVRO_CODE = '''
# Using Confluent Schema Registry (like in Java)
from confluent_kafka import SerializingProducer, DeserializingConsumer
from confluent_kafka.schema_registry import SchemaRegistryClient
from confluent_kafka.schema_registry.avro import AvroSerializer, AvroDeserializer

# Schema Registry client
schema_registry_conf = {'url': 'http://localhost:8081'}
schema_registry = SchemaRegistryClient(schema_registry_conf)

# Avro schema (like @AvroSchema in Java)
user_schema_str = """
{
    "type": "record",
    "name": "User",
    "fields": [
        {"name": "id", "type": "int"},
        {"name": "name", "type": "string"},
        {"name": "email", "type": "string"}
    ]
}
"""

# Serializer
avro_serializer = AvroSerializer(
    schema_registry,
    user_schema_str,
    to_dict=lambda user, ctx: user  # Convert object to dict
)

# Producer with Avro
producer_conf = {
    'bootstrap.servers': 'localhost:9092',
    'key.serializer': StringSerializer('utf_8'),
    'value.serializer': avro_serializer,
}

producer = SerializingProducer(producer_conf)

# Send Avro message
producer.produce(
    topic='users',
    key='user-123',
    value={'id': 123, 'name': 'John', 'email': 'john@example.com'}
)
'''
print(AVRO_CODE)

# =============================================================================
# 6. KAFKA IN FASTAPI MICROSERVICE
# =============================================================================

print("\n" + "=" * 70)
print("6. KAFKA IN FASTAPI MICROSERVICE")
print("=" * 70)

FASTAPI_KAFKA = '''
# Complete FastAPI + Kafka microservice

from fastapi import FastAPI, HTTPException
from contextlib import asynccontextmanager
from aiokafka import AIOKafkaProducer, AIOKafkaConsumer
from pydantic import BaseModel
import asyncio
import json

# =================== Models ===================
class OrderEvent(BaseModel):
    order_id: str
    user_id: str
    amount: float
    action: str  # created, paid, shipped

# =================== Kafka Setup ===================
producer: AIOKafkaProducer = None
consumer_task = None

async def create_producer():
    return AIOKafkaProducer(
        bootstrap_servers='localhost:9092',
        value_serializer=lambda v: json.dumps(v).encode('utf-8')
    )

async def consume_events():
    """Background consumer (like @KafkaListener)."""
    consumer = AIOKafkaConsumer(
        'payment-events',
        bootstrap_servers='localhost:9092',
        group_id='order-service',
        value_deserializer=lambda m: json.loads(m.decode('utf-8'))
    )
    await consumer.start()
    try:
        async for msg in consumer:
            await handle_payment_event(msg.value)
    finally:
        await consumer.stop()

async def handle_payment_event(event: dict):
    """Process payment events."""
    print(f"Received payment event: {event}")
    # Update order status, etc.

# =================== App Lifecycle ===================
@asynccontextmanager
async def lifespan(app: FastAPI):
    global producer, consumer_task
    
    # Startup
    producer = await create_producer()
    await producer.start()
    consumer_task = asyncio.create_task(consume_events())
    
    yield
    
    # Shutdown
    await producer.stop()
    consumer_task.cancel()

app = FastAPI(lifespan=lifespan)

# =================== Endpoints ===================
@app.post("/orders")
async def create_order(order: OrderEvent):
    """Create order and publish event."""
    # Save to database...
    
    # Publish event (like kafkaTemplate.send())
    await producer.send_and_wait(
        'order-events',
        value=order.model_dump()
    )
    
    return {"status": "created", "order_id": order.order_id}

@app.get("/health")
async def health():
    return {"status": "UP", "kafka": "connected"}
'''
print(FASTAPI_KAFKA)

# =============================================================================
# 7. COMPARISON SUMMARY
# =============================================================================

print("\n" + "=" * 70)
print("7. JAVA vs PYTHON KAFKA SUMMARY")
print("=" * 70)

SUMMARY = """
┌─────────────────────────────────────────────────────────────────────────────┐
│                    JAVA vs PYTHON KAFKA COMPARISON                          │
├───────────────────────────────┬─────────────────────────────────────────────┤
│ Java (Spring Kafka)           │ Python                                      │
├───────────────────────────────┼─────────────────────────────────────────────┤
│ KafkaTemplate                 │ Producer / AIOKafkaProducer                 │
│ @KafkaListener                │ consumer.poll() / async for msg in consumer │
│ ProducerRecord                │ producer.produce(topic, value, key)         │
│ ConsumerRecord                │ Message object                              │
│ @EnableKafka                  │ Not needed                                  │
│ KafkaAutoConfiguration        │ Manual setup                                │
│ StringSerializer              │ value_serializer=lambda...                  │
│ JsonSerializer                │ json.dumps().encode()                       │
│ AvroSerializer                │ AvroSerializer (same library)               │
├───────────────────────────────┼─────────────────────────────────────────────┤
│ Libraries:                    │ Libraries:                                  │
│ - spring-kafka                │ - confluent-kafka (official, fast)          │
│ - spring-cloud-stream         │ - aiokafka (async, FastAPI)                 │
│ - reactor-kafka               │ - kafka-python (pure Python)                │
└───────────────────────────────┴─────────────────────────────────────────────┘

KEY INSIGHT:
Your Kafka knowledge transfers directly. The concepts are identical:
- Topics, partitions, consumer groups
- Offset management
- Exactly-once semantics
- Schema Registry

Only the syntax changes!
"""
print(SUMMARY)

print("\n" + "=" * 70)
print("✅ Kafka in Python Complete!")
print("=" * 70)
