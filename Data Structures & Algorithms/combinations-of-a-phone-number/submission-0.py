class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        
        if digits == "":
            return []
        
        return self.permutes(digits)

    def permutes(self, digits):
        if digits == "":
            return [""]

        permutes = self.permutes(digits[1:])
        digitsMap = {"2": ["a", "b", "c"], "3": ["d", "e", "f"], "4": ["g", "h", "i"], "5": ["j", "k", "l"], "6": ["m", "n", "o"], "7": ["p", "q", "r", "s"], "8": ["t", "u", "v"], "9": ["w", "x", "y", "z"]}
        
        result = []
        for permute in permutes:
            for letter in digitsMap[digits[0]]:    
                result.append(f"{letter}{permute}")
        
        return result