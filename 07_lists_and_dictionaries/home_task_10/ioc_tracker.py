# ioc_tracker.py
# Menu program that tracks indicators of compromise (IOCs) in a login log
ALERT_LIMIT = 3
LOG = [
    ("09:01", "OK", "sara", "192.0.2.5"),
    ("09:02", "FAILED", "admin", "192.0.2.7"),
    ("09:03", "FAILED", "root", "192.0.2.7"),
    ("09:04", "FAILED", "admin", "203.0.113.9"),
    ("09:05", "OK", "omar", "198.51.100.4"),
    ("09:06", "FAILED", "admin", "192.0.2.7"),
    ("09:07", "FAILED", "sara", "198.51.100.4"),
    ("09:08", "OK", "lina", "192.0.2.5"),
    ("09:09", "FAILED", "root", "203.0.113.9"),
    ("09:10", "FAILED", "guest", "192.0.2.7"),
]
BLOCKLIST = {"203.0.113.9", "198.51.100.66"}
watchlist = set()


def failed_events():
    """Return a list of the FAILED tuples of LOG"""
    result = []
    for event in LOG:
        if event[1] == "FAILED":
            result.append(event)
    return result


def count_by_ip(events):
    """Return a dictionary IP -> number of events"""
    counts = {}
    for event in events:
        ip = event[3]
        counts[ip] = counts.get(ip, 0) + 1
    return counts


def users_of(events):
    """Return the set of user names in events"""
    users = set()
    for event in events:
        users.add(event[2])
    return users


def group_by_user(events):
    """Return a dictionary user -> list of IPs"""
    group = {}
    for event in events:
        user = event[2]
        if user not in group:
            group[user] = []
        group[user].append(event[3])
    return group


def top_ip(counts):
    """Return a tuple (ip, count) of the largest count"""
    best_ip = None
    best_count = 0
    for ip in sorted(counts):
        if counts[ip] > best_count:
            best_ip = ip
            best_count = counts[ip]
    return (best_ip, best_count)


def show_summary():
    
    """Menu 1: show how many events, failures and IPs the log has."""
    bad = failed_events()
    print("Events:", len(LOG))
    print("Failed:", len(bad))
    print("Unique IPs:", len(count_by_ip(LOG)))
    print("Users with failures:", ", ".join(sorted(users_of(bad))))


def show_counts():
    """Menu 2: list failed attempts for each IP, mark ALERT, then show the top one."""
    counts = count_by_ip(failed_events())
    for ip in sorted(counts):
        line = f"{ip}: {counts[ip]}"
        if counts[ip] >= ALERT_LIMIT:
            line += " ALERT"
        print(line)
    ip, count = top_ip(counts)
    print(f"Top: {ip} ({count})")


def show_user(user):
    """Menu 3: show how many times a user failed and from which IPs."""
    group = group_by_user(failed_events())
    if user not in group:
        print(f"No failures for {user}.")
        return
    ips = sorted(set(group[user]))
    print(f"{user}: {len(group[user])} failures from {', '.join(ips)}")


def show_blocked():
    """Menu 4: show which IPs from the block list appear in the log."""
    seen = set(count_by_ip(LOG)) & BLOCKLIST
    print("Block-listed IPs seen:", ", ".join(sorted(seen)))


def watch(ip):
    """Menu 5: put a new IP on the watchlist, then show the whole watchlist."""
    if ip in watchlist:
        print("Already watched.")
    else:
        watchlist.add(ip)
        events = count_by_ip(LOG).get(ip, 0)
        print(f"Watching {ip}: {events} events")
    print("Watchlist:", ", ".join(sorted(watchlist)))


def show_menu():
    """Print the menu."""
    print("IOC TRACKER")
    print("1. Summary")
    print("2. Failures by IP")
    print("3. Look up a user")
    print("4. Block-list check")
    print("5. Watch an IP")
    print("q. Quit")


show_menu()
while True:
    choice = input("Choice: ").strip().lower()
    if choice == "q":
        print("Bye.")
        break
    elif choice == "1":
        show_summary()
    elif choice == "2":
        show_counts()
    elif choice == "3":
        user = input("User: ").strip().lower()
        show_user(user)
    elif choice == "4":
        show_blocked()
    elif choice == "5":
        ip = input("IP: ").strip()
        watch(ip)
    else:
        print("Unknown choice.")