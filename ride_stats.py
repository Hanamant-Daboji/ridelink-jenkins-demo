import json
from datetime import datetime

rides = [
    {"id": 1, "user": "alice", "distance_km": 12.4, "duration_min": 22},
    {"id": 2, "user": "bob",   "distance_km": 3.1,  "duration_min": 9},
    {"id": 3, "user": "alice", "distance_km": 6.7,  "duration_min": 14},
    {"id": 4, "user": "carol", "distance_km": 25.0, "duration_min": 48},
]

def compute_stats(rides):
    total_rides = len(rides)
    total_distance = sum(r["distance_km"] for r in rides)
    total_duration = sum(r["duration_min"] for r in rides)
    avg_distance = total_distance / total_rides
    avg_duration = total_duration / total_rides
    users = {}
    for r in rides:
        users.setdefault(r["user"], {"rides": 0, "distance": 0})
        users[r["user"]]["rides"] += 1
        users[r["user"]]["distance"] += r["distance_km"]
    return {
        "generated_at": datetime.utcnow().isoformat() + "Z",
        "total_rides": total_rides,
        "total_distance_km": round(total_distance, 2),
        "total_duration_min": total_duration,
        "avg_distance_km": round(avg_distance, 2),
        "avg_duration_min": round(avg_duration, 2),
        "by_user": users
    }

def main():
    stats = compute_stats(rides)
    with open("ride_stats_output.json", "w") as f:
        json.dump(stats, f, indent=2)
    print("Ride stats saved to ride_stats_output.json")
    print(json.dumps(stats, indent=2))

if __name__ == "__main__":
    main()
