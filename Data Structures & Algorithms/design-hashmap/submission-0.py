class MyHashMap:

    def __init__(self):
        self.size = 10
        self.array = [[] for _ in range(self.size)]

    def put(self, key: int, value: int) -> None:
        hashkey = key % self.size

        for i in range(len(self.array[hashkey])):
            if self.array[hashkey][i][0] == key:
                self.array[hashkey][i][1] = value
                return 

        self.array[hashkey].append([key,value])

        print(self.array)

    def get(self, key: int) -> int:
        hashkey = key % self.size
        for savedKey, savedVal in self.array[hashkey]:
            if savedKey == key:
                return savedVal

        return -1

    def remove(self, key: int) -> None:
        hashkey = key % self.size

        for i in range(len(self.array[hashkey])):
            if self.array[hashkey][i][0] == key:
                self.array[hashkey][i][0] = self.array[hashkey][-1][0]
                self.array[hashkey][i][1] = self.array[hashkey][-1][1]

                self.array[hashkey].pop(-1)
                break

# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)