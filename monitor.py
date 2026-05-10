import threading
import queue
import random
import time
import collections


data_queue = queue.Queue()
stop_event = threading.Event()

total_values = 0
overall_sum = 0
warning_count = 0


def sensor():
    while not stop_event.is_set():
        value = random.randint(0, 4095)
        high, low = value >> 8, value & 0xFF
        data_queue.put((high, low))
        time.sleep(0.1)


def monitor():
    global total_values, overall_sum, warning_count

    window = collections.deque(maxlen=10)

    while not stop_event.is_set():
        try:
            high, low = data_queue.get(timeout=0.5)
        except queue.Empty:
            continue

        value = (high << 8) | low
        window.append(value)

        total_values += 1
        overall_sum += value

        if len(window) == 10:
            running_avg = sum(window) / len(window)
            if running_avg > 3000:
                print(f"WARNING: Running avg = {running_avg:.1f} - too high!")
                warning_count += 1
            elif running_avg < 500:
                print(f"WARNING: Running avg = {running_avg:.1f} - too low!")
                warning_count += 1


t1 = threading.Thread(target=sensor)
t2 = threading.Thread(target=monitor)

t1.start()
t2.start()

time.sleep(20)
stop_event.set()

t1.join()
t2.join()

overall_avg = overall_sum / total_values if total_values > 0 else 0

print(f"\nTotal values received: {total_values}")
print(f"Overall average: {overall_avg:.1f}")
print(f"Threshold warnings: {warning_count}")