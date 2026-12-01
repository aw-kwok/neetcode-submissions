import bisect

class TimeMap:

    def __init__(self):
        self.people_map = defaultdict(list) # name -> (idx, mood)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.people_map[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        mood_list = self.people_map[key]
        idx = bisect.bisect_right(mood_list, timestamp, key = lambda x: x[0]) - 1
        return mood_list[idx][1] if idx >= 0 else ""
        
