# ip_counter.py
# Counts how many times each IP address appears and finds the most frequent one.

def count_ips(ips):
    """Return a dictionary: IP -> how many times it appears."""
    counts = {}
    for ip in ips:
        counts[ip] = counts.get(ip, 0) + 1
    return counts


def most_frequent(counts):
    """Return a tuple (ip, count) of the most frequent IP."""
    best_ip = None
    best_count = 0
    for ip in sorted(counts):
        if counts[ip] > best_count:
            best_ip = ip
            best_count = counts[ip]
    return (best_ip, best_count)


ips = input("IP addresses: ").split()
if not ips:
    print("No addresses.")
else:
    counts = count_ips(ips)
    print("Total:", len(ips))
    print("Unique:", len(counts))
    for ip in sorted(counts):
        print(f"{ip}: {counts[ip]}")
    ip, count = most_frequent(counts)
    print(f"Most frequent: {ip} ({count})")