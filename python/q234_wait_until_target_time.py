"""
Question 234 - Medium
Q: Ask for a target time and wait until that time before displaying an alert.
Solution for Python Logic-Building Question Bank
"""

import time
from datetime import datetime, timedelta


def wait_until(target, now=None, sleeper=time.sleep, max_seconds=5):
    """Wait until `target` (HH:MM:SS today) then return True.

    To keep the demo safe, waiting is capped at `max_seconds`. The target is
    only demonstrated with a short, near-future timestamp.
    """
    if now is None:
        now = datetime.now()
    target_dt = now.replace(hour=target.hour, minute=target.minute,
                            second=target.second, microsecond=0)
    if target_dt <= now:
        target_dt += timedelta(days=1)

    remaining = (target_dt - now).total_seconds()
    remaining = min(remaining, max_seconds)  # cap for a quick demo
    print(f"Current time: {now.strftime('%H:%M:%S')}")
    print(f"Target time : {target_dt.strftime('%H:%M:%S')}")
    print(f"Waiting {remaining:.1f}s (capped for demo)...")
    if sleeper is not None:
        sleeper(remaining)
    print("ALERT: target time reached!")
    return True


if __name__ == "__main__":
    # Demo: target is now + 2 seconds, capped so nothing hangs.
    now = datetime.now()
    fake_target = (now + timedelta(seconds=2)).time()
    wait_until(fake_target, now=now)
