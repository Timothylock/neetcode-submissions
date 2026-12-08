class TimeMap:

    def __init__(self):
        self.timestamps = {}
        self.data = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.timestamps:
            self.timestamps[key] = [timestamp]
        else:
            self.timestamps[key].append(timestamp)

        if key not in self.data:
            self.data[key] = [value]
        else:
            self.data[key].append(value)
        

    def get(self, key: str, timestamp: int) -> str:
        # TODO: BST
        if key not in self.timestamps:
            return "[error] Key not found"

        validTimestamps = self.timestamps[key]
        data = self.data[key]

        if validTimestamps[0] > timestamp:
            return ""

        lastValidIndex = 0
        for i, ts in enumerate(validTimestamps):
            if ts > timestamp:
                break
            
            lastValidIndex = i

        return data[lastValidIndex]

        
        
