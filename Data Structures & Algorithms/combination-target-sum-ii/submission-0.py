class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        
        self.result = []
        self.candidates = sorted(candidates)
        self.target = target

        self.search([], 0, 0)

        return self.result

    def search(self, subset: List[index], index: int, total: int) -> None:

        if total == self.target:
            self.result.append(subset[:])
            return
        
        if total > self.target or index == len(self.candidates):
            return
        

        subset.append(self.candidates[index])
        self.search(subset, index+1, total+self.candidates[index])
        subset.pop()

        nextIndex = index+1
        while nextIndex < len(self.candidates) and self.candidates[nextIndex] == self.candidates[index]:
            nextIndex += 1
        self.search(subset, nextIndex, total)
        
        return
