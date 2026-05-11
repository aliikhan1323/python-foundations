from abc import ABC, abstractmethod

# 1. Component: The 'Strategy' for writing logs
class LogStrategy(ABC):
    @abstractmethod
    def write(self, message: str):
        pass

class ConsoleWrite(LogStrategy):
    def write(self, message: str):
        print(f"[Console]: {message}")

class FileWrite(LogStrategy):
    def write(self, message: str):
        with open("data/app_v2.log", "a") as f:
            f.write(f"[File]: {message}\n")

# 2. Main Class: Uses Composition
class SmartLogger:
    def __init__(self, strategy: LogStrategy):
        self.strategy = strategy  # Composition: Logger HAS A strategy

    def log(self, message: str):
        self.strategy.write(message)