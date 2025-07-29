from threading import Thread
from multiprocessing import Process

def threaded_worker(task):
    Thread(target=task.process).start()

def process_worker(task):
    Process(target=task.process).start()
