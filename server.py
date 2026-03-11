import socket
import threading
import json
from storage import Storage
from pubsub import PubSub

import utils.transport
import utils.session
class RedisServer:
    def __init__(self, host='127.0.0.1', port=6379, capacity=1000):
        self.host = host
        self.port = port
        self.storage = Storage(capacity=capacity)
        self.pubsub = PubSub()
        self.running = False
        self.server_socket = None
    
    def start(self):
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.server_socket.bind((self.host, self.port))
        self.server_socket.listen(5)
        self.running = True
        
        print(f"Mini Redis Server started on {self.host}:{self.port}")
        
        try:
            while self.running:
                client_socket, address = self.server_socket.accept()
                print(f"Connection from {address}")
                client_thread = threading.Thread(
                    target=self.handle_client,
                    args=(client_socket,),
                    daemon=True
                )
                client_thread.start()
        except KeyboardInterrupt:
            print("\nShutting down server...")
        finally:
            self.stop()
    
    def stop(self):
        self.running = False
        self.storage.save_to_disk()
        if self.server_socket:
            self.server_socket.close()
        print("Server stopped")
    
    def handle_client(self, client_socket):
        try:
            while self.running:
                data = client_socket.recv(4096)
                if not data:
                    break
                
                try:
                    request = json.loads(data.decode('utf-8'))
                    response = self.process_command(request)
                    client_socket.send(json.dumps(response).encode('utf-8'))
                except json.JSONDecodeError:
                    error_response = {'status': 'error', 'message': 'Invalid JSON'}
                    client_socket.send(json.dumps(error_response).encode('utf-8'))
        except Exception as e:
            print(f"Error handling client: {e}")
        finally:
            client_socket.close()
    
    def process_command(self, request):
        command = request.get('command', '').upper()
        
        if command == 'GET':
            key = request.get('key')
            value = self.storage.get(key)
            return {'status': 'ok', 'value': value}
        
        elif command == 'SET':
            key = request.get('key')
            value = request.get('value')
            ttl = request.get('ttl')
            self.storage.set(key, value, ttl)
            return {'status': 'ok', 'message': 'OK'}
        
        elif command == 'DELETE':
            key = request.get('key')
            result = self.storage.delete(key)
            return {'status': 'ok', 'deleted': result}
        
        elif command == 'EXISTS':
            key = request.get('key')
            exists = self.storage.exists(key)
            return {'status': 'ok', 'exists': exists}
        
        elif command == 'KEYS':
            keys = self.storage.keys()
            return {'status': 'ok', 'keys': keys}
        
        elif command == 'TTL':
            key = request.get('key')
            ttl = self.storage.ttl(key)
            return {'status': 'ok', 'ttl': ttl}
        
        elif command == 'PUBLISH':
            channel = request.get('channel')
            message = request.get('message')
            count = self.pubsub.publish(channel, message)
            return {'status': 'ok', 'subscribers': count}
        
        elif command == 'SAVE':
            self.storage.save_to_disk()
            return {'status': 'ok', 'message': 'Data saved to disk'}
        
        else:
            return {'status': 'error', 'message': f'Unknown command: {command}'}

if __name__ == '__main__':
    server = RedisServer()
    server.start()
