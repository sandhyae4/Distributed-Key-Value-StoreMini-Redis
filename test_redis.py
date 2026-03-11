import time
import threading
from client import RedisClient

def test_basic_operations():
    print("\n=== Testing Basic Operations ===")
    client = RedisClient()
    if not client.connect():
        return
    
    # SET and GET
    client.set('user:1', 'Alice')
    print(f"GET user:1: {client.get('user:1')}")
    
    client.set('user:2', 'Bob')
    print(f"GET user:2: {client.get('user:2')}")
    
    # EXISTS
    print(f"EXISTS user:1: {client.exists('user:1')}")
    print(f"EXISTS user:999: {client.exists('user:999')}")
    
    # KEYS
    print(f"All keys: {client.keys()}")
    
    # DELETE
    client.delete('user:2')
    print(f"After DELETE user:2, EXISTS: {client.exists('user:2')}")
    
    client.disconnect()

def test_ttl():
    print("\n=== Testing TTL ===")
    client = RedisClient()
    if not client.connect():
        return
    
    # Set with TTL
    client.set('session:123', 'active', ttl=3)
    print(f"GET session:123: {client.get('session:123')}")
    print(f"TTL session:123: {client.ttl('session:123')} seconds")
    
    time.sleep(2)
    print(f"After 2 seconds, TTL: {client.ttl('session:123')} seconds")
    
    time.sleep(2)
    print(f"After 4 seconds total, GET: {client.get('session:123')}")
    
    client.disconnect()

def test_lru_eviction():
    print("\n=== Testing LRU Eviction ===")
    client = RedisClient()
    if not client.connect():
        return
    
    # Add multiple items (assuming capacity is set)
    for i in range(10):
        client.set(f'item:{i}', f'value_{i}')
    
    print(f"Total keys: {len(client.keys())}")
    
    # Access some items to move them to end
    client.get('item:0')
    client.get('item:1')
    
    client.disconnect()

def test_pubsub():
    print("\n=== Testing Pub/Sub ===")
    client = RedisClient()
    if not client.connect():
        return
    
    # Publish messages
    count = client.publish('news', 'Breaking news!')
    print(f"Published to 'news' channel, {count} subscribers received")
    
    count = client.publish('updates', 'System update available')
    print(f"Published to 'updates' channel, {count} subscribers received")
    
    client.disconnect()

def test_persistence():
    print("\n=== Testing Persistence ===")
    client = RedisClient()
    if not client.connect():
        return
    
    # Save data
    client.set('persistent:1', 'This should persist')
    client.set('persistent:2', 'Another persistent value')
    
    result = client.save()
    print(f"Save to disk: {'Success' if result else 'Failed'}")
    
    client.disconnect()

def run_all_tests():
    print("Starting Mini Redis Tests...")
    print("Make sure the server is running (python server.py)")
    
    test_basic_operations()
    test_ttl()
    test_lru_eviction()
    test_pubsub()
    test_persistence()
    
    print("\n=== All Tests Completed ===")

if __name__ == '__main__':
    run_all_tests()
