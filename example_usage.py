from client import RedisClient
import time

def main():
    print("=== Mini Redis Example Usage ===\n")
    
    # Create and connect client
    client = RedisClient()
    if not client.connect():
        print("Failed to connect. Make sure server is running!")
        return
    
    # Example 1: Basic SET and GET
    print("1. Basic Operations:")
    client.set('username', 'alice')
    client.set('email', 'alice@example.com')
    print(f"   Username: {client.get('username')}")
    print(f"   Email: {client.get('email')}")
    
    # Example 2: Working with numbers
    print("\n2. Storing Numbers:")
    client.set('counter', 42)
    client.set('price', 99.99)
    print(f"   Counter: {client.get('counter')}")
    print(f"   Price: {client.get('price')}")
    
    # Example 3: TTL (Time To Live)
    print("\n3. TTL Example:")
    client.set('temporary', 'This will expire', ttl=5)
    print(f"   Value: {client.get('temporary')}")
    print(f"   TTL: {client.ttl('temporary')} seconds")
    print("   Waiting 3 seconds...")
    time.sleep(3)
    print(f"   TTL after 3s: {client.ttl('temporary')} seconds")
    print("   Waiting 3 more seconds...")
    time.sleep(3)
    print(f"   Value after expiry: {client.get('temporary')}")
    
    # Example 4: EXISTS and DELETE
    print("\n4. EXISTS and DELETE:")
    client.set('test_key', 'test_value')
    print(f"   EXISTS test_key: {client.exists('test_key')}")
    client.delete('test_key')
    print(f"   After DELETE, EXISTS: {client.exists('test_key')}")
    
    # Example 5: List all keys
    print("\n5. List All Keys:")
    client.set('key1', 'value1')
    client.set('key2', 'value2')
    client.set('key3', 'value3')
    print(f"   All keys: {client.keys()}")
    
    # Example 6: Pub/Sub
    print("\n6. Publish Messages:")
    count = client.publish('notifications', 'Hello subscribers!')
    print(f"   Published to {count} subscribers")
    
    # Example 7: Save to disk
    print("\n7. Persistence:")
    client.set('persistent_data', 'This will be saved to disk')
    if client.save():
        print("   Data saved successfully!")
    
    # Cleanup
    print("\n8. Cleanup:")
    for key in ['username', 'email', 'counter', 'price', 'key1', 'key2', 'key3']:
        client.delete(key)
    print(f"   Remaining keys: {client.keys()}")
    
    client.disconnect()
    print("\n=== Example Complete ===")

if __name__ == '__main__':
    main()
