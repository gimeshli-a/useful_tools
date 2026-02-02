import random
import time

MIN_DELAY = 1  # Minimum delay in seconds
MAX_DELAY = 5  # Maximum delay in seconds

def random_delay(min_sec=MIN_DELAY, max_sec=MAX_DELAY):
    """
    Introduces a random delay to simulate user behavior.

    Args:
        min_sec (float): Minimum delay in seconds.
        max_sec (float): Maximum delay in seconds.
    """
    delay = random.uniform(min_sec, max_sec)
    print(f"Waiting for {delay:.2f} seconds...")
    time.sleep(delay)

if __name__ == "__main__":
    random_delay()
