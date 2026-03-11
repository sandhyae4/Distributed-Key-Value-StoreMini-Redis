# Mini Redis - Distributed Key-Value Store

A lightweight, Redis-like key-value store implementation in Python with support for GET/SET operations, TTL (Time To Live), Pub/Sub messaging, LRU eviction, and disk persistence.

## Features

- **GET/SET Operations**: Basic key-value storage and retrieval
- **TTL (Time To Live)**: Automatic expiration of keys after specified time
- **Pub/Sub**: Publish-subscribe messaging pattern for real-time communication
- **LRU Eviction**: Least Recently Used cache eviction policy
- **Disk Persistence**: Save and load data from disk
- **Multi-threaded**: Handle multiple concurrent clients
- **Thread-safe**: All operations are thread-safe

## Project Structure

```
mini-redis/
├── storage.py      # LRU cache and storage management
├── pubsub.py       # Publish-Subscribe implementation
├── server.py       # Redis server implementation
├── client.py       # Redis client implementation
├── test_redis.py   # Test suite
└── README.md       # Documentation
```

## Installation

No external dependencies required! Uses only Python standard library.

```bash
cd mini-redis
```

## Usage

### 1. Start the Server

```bash
python server.py
```

The server will start on `127.0.0.1:6379` by default.

### 2. Use the Client

```python
from client import RedisClient

# Connect to server
client = RedisClient()
client.connect()

# SET and GET
client.set('name', 'John Doe')
value = client.get('name')
print(value)  # Output: John Doe

# SET with TTL (expires in 10 seconds)
client.set('session', 'abc123', ttl=10)

# Check TTL
remaining = client.ttl('session')
print(f"Expires in {remaining} seconds")

# DELETE
client.delete('name')

# EXISTS
exists = client.exists('name')
print(exists)  # Output: False

# Get all KEYS
keys = client.keys()
print(keys)

# Pub/Sub
client.publish('news', 'Breaking news!')

# Save to disk
client.save()

# Disconnect
client.disconnect()
```

### 3. Run Tests

```bash
python test_redis.py
```

## Supported Commands

| Command | Description | Example |
|---------|-------------|---------|
| GET | Get value by key | `client.get('key')` |
| SET | Set key-value pair | `client.set('key', 'value')` |
| SET with TTL | Set with expiration | `client.set('key', 'value', ttl=60)` |
| DELETE | Delete a key | `client.delete('key')` |
| EXISTS | Check if key exists | `client.exists('key')` |
| KEYS | Get all keys | `client.keys()` |
| TTL | Get remaining time | `client.ttl('key')` |
| PUBLISH | Publish message | `client.publish('channel', 'msg')` |
| SAVE | Save to disk | `client.save()` |

## Configuration

### Server Configuration

```python
server = RedisServer(
    host='127.0.0.1',  # Server host
    port=6379,          # Server port
    capacity=1000       # LRU cache capacity
)
```

### Client Configuration

```python
client = RedisClient(
    host='127.0.0.1',  # Server host
    port=6379           # Server port
)
```

## Features in Detail

### LRU Eviction
When the cache reaches its capacity, the least recently used items are automatically evicted.

### TTL (Time To Live)
Keys can be set with an expiration time. A background thread automatically removes expired keys.

### Pub/Sub
Publish messages to channels. Multiple subscribers can listen to the same channel.

### Disk Persistence
Data is automatically saved to `data.db` file when the server shuts down and loaded on startup.

## Example Use Cases

### Session Management
```python
client.set('session:user123', 'active', ttl=3600)  # 1 hour session
```

### Caching
```python
client.set('cache:product:456', product_data)
cached = client.get('cache:product:456')
```

### Real-time Notifications
```python
client.publish('notifications', 'New message received')
```

## Architecture

- **Storage Layer**: LRU cache with OrderedDict for O(1) operations
- **TTL Management**: Background thread for automatic cleanup
- **Networking**: TCP socket server with JSON protocol
- **Concurrency**: Threading with locks for thread-safety
- **Persistence**: Pickle-based serialization

## Limitations

- Single-node (not distributed across multiple servers)
- In-memory storage (limited by RAM)
- No authentication/authorization
- Simple JSON protocol (not Redis protocol compatible)

## Future Enhancements

- [ ] Redis protocol (RESP) support
- [ ] Replication and clustering
- [ ] More data structures (Lists, Sets, Hashes)
- [ ] Authentication
- [ ] AOF (Append Only File) persistence
- [ ] Transactions

## License

MIT License - Free to use for educational and commercial purposes.

## Contributors

Group Project - Mini Redis Implementation
