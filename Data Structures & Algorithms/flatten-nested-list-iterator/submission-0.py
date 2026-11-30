class NestedIterator:
    def __init__(self, nestedList: List[NestedInteger]):
        self.nestedList = nestedList
        self.flattenList = []
        self.index = 0

        def dfs(array):
            if array == []:
                return 

            for i in range(len(array)):
                if array[i].isInteger():
                    self.flattenList.append(array[i].getInteger())
                else:
                    dfs(array[i].getList())
            
            return 
        dfs(nestedList)
        print(self.flattenList)

    def next(self) -> int:
        if self.hasNext():
            res = self.flattenList[self.index]
            self.index += 1
            return res
    def hasNext(self) -> bool:
        return self.index < len(self.flattenList)
