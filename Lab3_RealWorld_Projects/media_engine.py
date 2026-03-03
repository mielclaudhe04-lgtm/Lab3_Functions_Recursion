# media_engine.py

def monitor(func):
    """Decorator that logs processing start and completion."""
    def wrapper(*args, **kwargs):
        print("Processing Started")
        result = func(*args, **kwargs)
        print("Processing Completed")
        return result
    return wrapper


def play_count_stream(limit):
    """Generator that yields squared even numbers below limit."""
    for num in range(limit):
        if num % 2 == 0:
            yield num ** 2


@monitor
def process_stream(limit):
    """Processes the stream and aggregates results."""
    total_plays = 0
    records_processed = 0

    for play in play_count_stream(limit):
        print(f"Generated Play Count: {play}")
        total_plays += play
        records_processed += 1

    print(f"Total Plays: {total_plays}")
    print(f"Number of Records Processed: {records_processed}")

    return total_plays, records_processed