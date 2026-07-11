capital = {
    "france": "paris",
    "germany": "berlin",
    "nigeria": "abuja"
}

travel_log = {
    "france": {
     "cities_visited": ["paris", "lille", "dijon"],
     "total_visits": 12
    },
    "germany": {
        "cities_visited": ["stuggart", "berlin"],
        "total_visits": 5
    }
}

# print(travel_log["france"][1])
#
# nested_list = ["a", "b"["c", "d"]]
# print(nested_list[2][1])

print(travel_log["france"]["cities_visited"][1])