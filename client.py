import socket
import json
import threading

class RedisClient:
    def __init__(self, host='127.0.0.1', port=6379):
        self.host = host
        self.port = port
        self.socket = None
        self.connected = False
        self.subscribers = {}
    
    def connect(self):
        try:
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.socket.connect((self.host, self.port))
            self.connected = True
            print(f"Connected to Mini Redis at {self.host}:{self.port}")
            return True
        except Exception as e:
            print(f"Connection failed: {e}")
            return False
    
    def disconnect(self):
        if self.socket:
            self.socket.close()
            self.connected = False
            print("Disconnected from server")
    
    def send_command(self, command, **kwargs):
        if not self.connected:
            return {'status': 'error', 'message': 'Not connected'}
        
        try:
            request = {'command': command, **kwargs}
            self.socket.send(json.dumps(request).encode('utf-8'))
            response = self.socket.recv(4096)
            return json.loads(response.decode('utf-8'))
        except Exception as e:
            return {'status': 'error', 'message': str(e)}
    
    def get(self, key):
        response = self.send_command('GET', key=key)
        return response.get('value')
    
    def set(self, key, value, ttl=None):
        params = {'key': key, 'value': value}
        if ttl:
            params['ttl'] = ttl
        response = self.send_command('SET', **params)
        return response.get('status') == 'ok'
    
    def delete(self, key):
        response = self.send_command('DELETE', key=key)
        return response.get('deleted', False)
    
    def exists(self, key):
        response = self.send_command('EXISTS', key=key)
        return response.get('exists', False)
    
    def keys(self):
        response = self.send_command('KEYS')
        return response.get('keys', [])
    
    def ttl(self, key):
        response = self.send_command('TTL', key=key)
        return response.get('ttl', -1)
    
    def publish(self, channel, message):
        response = self.send_command('PUBLISH', channel=channel, message=message)
        return response.get('subscribers', 0)
    
    def save(self):
        response = self.send_command('SAVE')
        return response.get('status') == 'ok'

if __name__ == '__main__':
    client = RedisClient()
    if client.connect():
        # Example usage
        client.set('name', 'John Doe')
        print(f"GET name: {client.get('name')}")
        
        client.set('temp', 'temporary', ttl=5)
        print(f"GET temp: {client.get('temp')}")
        print(f"TTL temp: {client.ttl('temp')} seconds")
        
        print(f"All keys: {client.keys()}")
        
        client.disconnect()
