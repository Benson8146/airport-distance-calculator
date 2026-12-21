#!/usr/bin/env python3
"""Great-circle distance between airports, by IATA code.

Examples:
    python3 airport_distance.py HKG MAD
    python3 airport_distance.py MAN PVG
"""

from __future__ import annotations

import argparse
import math

# IATA code -> (name, latitude, longitude)
AIRPORTS: dict[str, tuple[str, float, float]] = {
    "HKG": ("Hong Kong", 22.308, 113.918),
    "MAD": ("Madrid Barajas", 40.498, -3.568),
    "BCN": ("Barcelona El Prat", 41.297, 2.078),
    "MAN": ("Manchester", 53.354, -2.275),
    "LHR": ("London Heathrow", 51.470, -0.454),
    "CDG": ("Paris Charles de Gaulle", 49.009, 2.548),
    "FRA": ("Frankfurt", 50.033, 8.562),
    "AMS": ("Amsterdam Schiphol", 52.308, 4.764),
    "IST": ("Istanbul", 41.275, 28.752),
    "PVG": ("Shanghai Pudong", 31.144, 121.808),
    "SHA": ("Shanghai Hongqiao", 31.198, 121.336),
    "PEK": ("Beijing Capital", 40.079, 116.603),
    "PKX": ("Beijing Daxing", 39.509, 116.411),
    "CAN": ("Guangzhou Baiyun", 23.392, 113.299),
    "SZX": ("Shenzhen Bao'an", 22.639, 113.811),
    "NKG": ("Nanjing Lukou", 31.742, 118.862),
    "DXB": ("Dubai", 25.253, 55.365),
    "DOH": ("Doha Hamad", 25.273, 51.608),
    "SIN": ("Singapore Changi", 1.364, 103.992),
    "NRT": ("Tokyo Narita", 35.772, 140.393),
    "ICN": ("Seoul Incheon", 37.460, 126.441),
    "JFK": ("New York JFK", 40.641, -73.778),
    "LAX": ("Los Angeles", 33.941, -118.408),
    "SYD": ("Sydney", -33.939, 151.175),
}

EARTH_RADIUS_KM = 6371.0


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    d_phi = math.radians(lat2 - lat1)
    d_lambda = math.radians(lon2 - lon1)
    a = (math.sin(d_phi / 2) ** 2
         + math.cos(phi1) * math.cos(phi2) * math.sin(d_lambda / 2) ** 2)
    return 2 * EARTH_RADIUS_KM * math.asin(math.sqrt(a))


def distance_km(code_a: str, code_b: str) -> float:
    a = AIRPORTS[code_a.upper()]
    b = AIRPORTS[code_b.upper()]
    return haversine_km(a[1], a[2], b[1], b[2])


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Great-circle distance between two airports.")
    parser.add_argument("origin", help="IATA code, e.g. HKG")
    parser.add_argument("destination", help="IATA code, e.g. MAD")
    args = parser.parse_args()
    origin, destination = args.origin.upper(), args.destination.upper()
    for code in (origin, destination):
        if code not in AIRPORTS:
            parser.error(
                f"unknown airport {code}; known: "
                + ", ".join(sorted(AIRPORTS)))
    km = distance_km(origin, destination)
    print(f"{origin} ({AIRPORTS[origin][0]}) -> "
          f"{destination} ({AIRPORTS[destination][0]})")
    print(f"Great-circle distance: {km:,.0f} km ({km * 0.621371:,.0f} miles)")


if __name__ == "__main__":
    main()
