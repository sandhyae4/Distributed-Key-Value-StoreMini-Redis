import time
import threading
from collections import OrderedDict
import pickle
import os

class LRUCache:
    def __init__(self, capacity=1000):
        self.cache = OrderedDict()
        self.capacity = capacity
        self.lock = threading.Lock()
    
    def get(self, key):
        with self.lock:
            if key not in self.cache:
                return None
            self.cache.move_to_end(key)
            return self.cache[key]
    
    def set(self, key, value):
        with self.lock:
            if key in self.cache:
                self.cache.move_to_end(key)
            self.cache[key] = value
            if len(self.cache) > self.capacity:
                self.cache.popitem(last=False)
    
    def delete(self, key):
        with self.lock:
            if key in self.cache:
                del self.cache[key]
                return True
            return False
    
    def exists(self, key):
        with self.lock:
            return key in self.cache
    
    def keys(self):
        with self.lock:
            return list(self.cache.keys())

class Storage:
    def __init__(self, capacity=1000, persist_file='data.db'):
        self.data = LRUCache(capacity)
        self.ttl_data = {}
        self.lock = threading.Lock()
        self.persist_file = persist_file
        self.load_from_disk()
        self.start_ttl_cleanup()
    
    def get(self, key):
        if self.is_expired(key):
            self.delete(key)
            return None
        return self.data.get(key)
    
    def set(self, key, value, ttl=None):
        self.data.set(key, value)
        if ttl:
            with self.lock:
                self.ttl_data[key] = time.time() + ttl
        elif key in self.ttl_data:
            with self.lock:
                del self.ttl_data[key]
    
    def delete(self, key):
        result = self.data.delete(key)
        with self.lock:
            if key in self.ttl_data:
                del self.ttl_data[key]
        return result
    
    def exists(self, key):
        if self.is_expired(key):
            self.delete(key)
            return False
        return self.data.exists(key)
    
    def keys(self):
        all_keys = self.data.keys()
        return [k for k in all_keys if not self.is_expired(k)]
    
    def is_expired(self, key):
        with self.lock:
            if key in self.ttl_data:
                return time.time() > self.ttl_data[key]
        return False
    
    def ttl(self, key):
        with self.lock:
            if key not in self.ttl_data:
                return -1
            remaining = self.ttl_data[key] - time.time()
            return int(remaining) if remaining > 0 else -2
    
    def start_ttl_cleanup(self):
        def cleanup():
            while True:
                time.sleep(1)
                expired_keys = []
                with self.lock:
                    for key, expiry in list(self.ttl_data.items()):
                        if time.time() > expiry:
                            expired_keys.append(key)
                for key in expired_keys:
                    self.delete(key)
        
        thread = threading.Thread(target=cleanup, daemon=True)
        thread.start()
    
    def save_to_disk(self):
        with self.lock:
            data_snapshot = {
                'data': dict(self.data.cache),
                'ttl': self.ttl_data.copy()
            }
        with open(self.persist_file, 'wb') as f:
            pickle.dump(data_snapshot, f)
    
    def load_from_disk(self):
        if os.path.exists(self.persist_file):
            try:
                with open(self.persist_file, 'rb') as f:
                    data_snapshot = pickle.load(f)
                    for key, value in data_snapshot['data'].items():
                        self.data.set(key, value)
                    with self.lock:
                        self.ttl_data = data_snapshot['ttl']
            except Exception as e:
                print(f"Error loading from disk: {e}")
