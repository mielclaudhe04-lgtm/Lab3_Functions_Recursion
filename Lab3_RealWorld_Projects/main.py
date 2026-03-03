# main.py

from access_control import CONTROL_NUM, FAVORITE_ARTIST
from media_engine import process_stream


def main():
    limit = CONTROL_NUM + len(FAVORITE_ARTIST)

    print(f"CONTROL_NUM Used: {CONTROL_NUM}")
    print(f"FAVORITE_ARTIST Used: {FAVORITE_ARTIST}")
    print(f"Computed Stream Limit: {limit}")

    total, records = process_stream(limit)

    print(f"Final Total Plays: {total}")
    print(f"Final Records Processed: {records}")


if __name__ == "__main__":
    main()