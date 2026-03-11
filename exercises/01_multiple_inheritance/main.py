class Logger:
    def log(self, msg):
        print(f"[LOG] {msg}")

class Notifier:
    def send_notification(self, msg):
        print(f"Notification: {msg}")

class System(Logger, Notifier):
    def process(self):
        self.log("Processing data...")
        self.send_notification("Process completed")

system = System()
system.process()

