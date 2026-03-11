import threading
from collections import defaultdict

class PubSub:
    def __init__(self):
        self.channels = defaultdict(list)
        self.lock = threading.Lock()
    
    def subscribe(self, channel, callback):
        with self.lock:
            self.channels[channel].append(callback)
    
    def unsubscribe(self, channel, callback):
        with self.lock:
            if channel in self.channels:
                if callback in self.channels[channel]:
                    self.channels[channel].remove(callback)
                if not self.channels[channel]:
                    del self.channels[channel]
    
    def publish(self, channel, message):
        with self.lock:
            subscribers = self.channels.get(channel, []).copy()
        
        count = 0
        for callback in subscribers:
            try:
                threading.Thread(target=callback, args=(message,), daemon=True).start()
                count += 1
            except Exception as e:
                print(f"Error publishing to subscriber: {e}")
        return count
    
    def channels_list(self):
        with self.lock:
            return list(self.channels.keys())
    
    def subscribers_count(self, channel):
        with self.lock:
            return len(self.channels.get(channel, []))
