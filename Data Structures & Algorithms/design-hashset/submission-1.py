class MyHashSet:

    def __init__(self):
        self.container = [0] * 1_000_001

    def add(self, key: int) -> None:
        self.container[key] = 1

    def remove(self, key: int) -> None:
        self.container[key] = 0

    def contains(self, key: int) -> bool:
        val = self.container[key]
        return val > 0



# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)