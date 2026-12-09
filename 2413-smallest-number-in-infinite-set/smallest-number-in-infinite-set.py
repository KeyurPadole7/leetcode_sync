class SmallestInfiniteSet:

    def __init__(self):
        self.lst = [i for i in range(1,1001)]

    def popSmallest(self) -> int:
        return self.lst.pop(0)

    def addBack(self, num: int) -> None:
        i = 0
        while i<1001:
            if self.lst[i]==num:
                return
            if self.lst[i]>num:
                break
            i+=1

        self.lst.insert(i,num)

# Your SmallestInfiniteSet object will be instantiated and called as such:
# obj = SmallestInfiniteSet()
# param_1 = obj.popSmallest()
# obj.addBack(num)