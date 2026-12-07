class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        
        self.candidates = sorted(candidates)
        self.target = target
        self.result = []

        self.search([], 0, 0)

        return self.result
    
    def search(self, subset, total, index):

        if total == self.target:
            self.result.append(subset.copy())
            return
        
        if total > self.target or index == len(self.candidates):
            return
        
        subset.append(self.candidates[index])
        self.search(subset, total + self.candidates[index], index+1)
        subset.pop()

        newIndex = index + 1
        while newIndex < len(self.candidates) and self.candidates[newIndex] == self.candidates[index]:
            newIndex += 1
        
        self.search(subset, total, newIndex)

        return
