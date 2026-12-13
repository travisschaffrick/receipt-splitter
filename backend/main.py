import re
from collections import defaultdict

def parse_items(filename):
    with open(filename, 'r') as f:
        lines = [line.strip() for line in f if line.strip()]

    items = []
    i = 0

    while i < len(lines) - 3:
        name = lines[i]

        # Check if next lines match expected pattern
        if (
            lines[i+1].isdigit() and
            lines[i+2].startswith('$') and
            lines[i+3].startswith('$')
        ):
            qty = int(lines[i+1])
            price_each = float(lines[i+2].replace('$', ''))
            total_price = float(lines[i+3].replace('$', ''))

            items.append({
                "name": name,
                "qty": qty,
                "price_each": price_each,
                "total_price": total_price
            })

            i += 4  # jump to next item
        else:
            i += 1  # skip garbage/header line

    return items

def main():
    items = parse_items("input")

    # Itemized split?
    itemized = input("Would you like a list of who bought what at the end? (y/n)")

    # Who paid upfront
    shoppers = input("Enter initials of shopper(s) (space separated): ").split()

    # Track balances
    owes = defaultdict(float)
    people = set(shoppers)  # track everyone involved
    bought = {s:[] for s in shoppers}

    print("\n--- Item Splitting ---\n")

    for item in items:
        print(f"\nItem: {item['name']} (${item['total_price']:.2f})")

        raw = input(
            "Who is using this item? "
        ).strip()

        if raw == "":
            users = shoppers[:]  # split evenly among all shoppers
        else:
            users = raw.split()
            people.update(users)

        total_shares = len(users)
        share_value = item['total_price'] / total_shares

        for u in users:
            owes[u] += share_value
            bought[u].append(item['name'])


    if itemized.lower() == "y":
        print("\n--- Purchased ---\n")

        for person in sorted(owes.keys()):
            print("\n" * 3)
            print(f"{person} Bought")
            for item in bought[person]:
                print(item)

    print("\n" * 3)
    print("\n--- Totals ---\n")

    for person in sorted(owes.keys()):
        print(f"{person}: ${owes[person]:.2f}")




if __name__ == "__main__":
    main()
