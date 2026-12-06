# port_book.py
# Looks up port numbers in a dictionary of services and counts known and unknown ports.
SERVICES = {22: "ssh", 25: "smtp", 53: "dns", 80: "http", 443: "https"}


def describe(port):
    """Return the service name of a port, or unknown."""
    return SERVICES.get(port, "unknown")


known = []
unknown = []
while True:
    text = input("Port (or done): ")
    if text == "done":
        break
    if not text.isdigit():
        print("Not a number.")
        continue
    port = int(text)
    name = describe(port)
    print(f"{port}: {name}")
    if name == "unknown":
        unknown.append(port)
    else:
        known.append(port)

print(f"Known: {len(known)}, Unknown: {len(unknown)}")
print("Unknown ports:", sorted(unknown))