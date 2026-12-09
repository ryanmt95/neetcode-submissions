class Solution:
    def generateParenthesis(self, n: int) -> List[str]:

        self.n = n
        self.result = []

        self.search("", 0, 0)

        return self.result
    
    def search(self, substring, openBrackets, closeBrackets):

        if openBrackets == self.n and closeBrackets == self.n:
            self.result.append(substring)
            return

        if openBrackets < self.n:
            self.search(substring + "(", openBrackets + 1, closeBrackets)
        
        if closeBrackets < openBrackets:
            self.search(substring + ")", openBrackets, closeBrackets+1)
        
        return