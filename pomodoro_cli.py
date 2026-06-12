import sys
import time


def countdown(minutes):
    secs = minutes * 60
    try:
        while secs > 0:
            m, s = divmod(secs, 60)
            print(f"\r{m:02d}:{s:02d}", end="", flush=True)
            time.sleep(1)
            secs -= 1
        print("\r00:00 - done!")
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    mins = int(sys.argv[1]) if len(sys.argv) > 1 else 25
    countdown(mins)
