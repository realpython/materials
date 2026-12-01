families_by_city = {
    "Midtown": ["Powell", "Brantley", "Young"],
    "Norcross": ["Montgomery"],
    "Ackworth": [],
}


def no_families(cities):
    for city in cities:
        if not families_by_city[city]:
            print(f"No families in {city}.")


no_families(families_by_city)
