import math

MAX_ZONES = 50


def parse_transit_corridor(corridor_code):
    # Bug fix: None / non-string input crashed on .strip()
    if not isinstance(corridor_code, str):
        return "Invalid corridor: input must be text like DT-UP-3"

    parts = corridor_code.strip().split('-')
    # Bug fix: missing or extra '-' crashed the 3-way unpack
    if len(parts) != 3:
        return "Invalid corridor: expected format ORIGIN-DEST-ZONES"

    orig, dest, zones_str = (p.strip() for p in parts)
    # Bug fix: empty origin/destination was accepted
    if not orig or not dest:
        return "Invalid corridor: origin and destination cannot be empty"

    # Bug fix: non-numeric zones crashed int()
    if not zones_str.isascii() or not zones_str.isdigit():
        return "Invalid corridor: zones must be a whole number"

    zones = int(zones_str)
    # Bug fix: zero / huge zone counts gave nonsense fares
    if zones < 1 or zones > MAX_ZONES:
        return f"Invalid corridor: zones must be between 1 and {MAX_ZONES}"

    base_fare = 2.50 + (zones * 0.75)
    return f"Route {orig.upper()}->{dest.upper()}: {zones} Zones, Fare ${base_fare:.2f}"


def lookup_concession_discount(category_name):
    # Bug fix: None / non-string input crashed on .strip()
    if not isinstance(category_name, str):
        return None

    category = category_name.strip().upper()
    discounts = {
        "STANDARD": 1.00,
        "STUDENT": 0.50,
        "SENIOR": 0.35,
        "MILITARY": 0.20,
        "CHILD": 0.00
    }
    # Bug fix: unknown category raised KeyError
    return discounts.get(category)


def compute_passenger_density(occupancy_ratio_str):
    # Bug fix: None / non-string input crashed on .split()
    if not isinstance(occupancy_ratio_str, str):
        return None

    parts = occupancy_ratio_str.split('/')
    # Bug fix: missing or extra '/' crashed the 2-way unpack
    if len(parts) != 2:
        return None

    # Bug fix: non-numeric text crashed float()
    try:
        passengers = float(parts[0])
        km = float(parts[1])
    except ValueError:
        return None

    # Bug fix: 'nan' / 'inf' were accepted as numbers
    if not math.isfinite(passengers) or not math.isfinite(km):
        return None
    # Bug fix: km = 0 raised ZeroDivisionError; negatives made no sense
    if passengers < 0 or km <= 0:
        return None

    density = passengers / km
    # Bug fix: a huge passengers / tiny km overflowed to inf
    if not math.isfinite(density):
        return None
    return round(density, 2)


def main():
    print("==== Running parse_transit_corridor ====")
    c_input = input("Enter corridor (e.g. DT-UP-3): ")
    print(parse_transit_corridor(c_input))

    print("\n==== Running lookup_concession_discount ====")
    cat_input = input("Enter concession category (e.g. STUDENT, SENIOR): ")
    multiplier = lookup_concession_discount(cat_input)
    if multiplier is None:
        print("Invalid concession category")
    else:
        print("Multiplier:", multiplier)

    print("\n==== Running compute_passenger_density ====")
    d_input = input("Enter passengers/km (e.g. 50/10.0): ")
    density = compute_passenger_density(d_input)
    if density is None:
        print("Invalid input: use passengers/km with km greater than 0")
    else:
        print("Density:", density)


if __name__ == "__main__":
    main()