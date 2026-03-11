from .logger import Logger
from .notifier import Notifier

class Library(Logger, Notifier):
    def __init__(self):
        self.__publications = []

    def add(self, publication):
        self.__publications.append(publication)
        self.log(f"Added: {publication}")
        self.send_notification(f"New publication available: {publication}")

    def show_catalog(self):
        print("--- Catalog ---")
        for pub in self.__publications:
            print(pub)

    @property
    def catalog(self):
        return tuple(self.__publications)
