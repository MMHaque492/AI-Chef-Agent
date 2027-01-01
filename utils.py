import time


def exponential_backoff_retry(func, max_retries=3, initial_delay=1):
    for attempt in range(max_retries):
        try:
            return func()
        except Exception as e:
            if attempt == max_retries - 1:
                raise
            delay = initial_delay * (2 ** attempt)
            print(f'Attempt {attempt + 1} failed. Retrying in {delay} seconds...')
            time.sleep(delay)