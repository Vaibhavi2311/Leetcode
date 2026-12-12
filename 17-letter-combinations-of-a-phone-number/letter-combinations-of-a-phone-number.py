class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        '''mapping={
            "2":"abc","3":"def",
            "4":"ghi","5":"jkl",
            "6":"mno","7":"pqrs",
            "8":"tuv","9":"wxyz"
        }
        result=[]

        for a in mapping[digits[0]]:
            if len(digits) == 1:
                return list(mapping[digits[0]])
            for b in mapping[digits[1]]:
                result.append(a+b)
        return result'''
        if not digits:
            return []

        mapping={
            "2":"abc","3":"def",
            "4":"ghi","5":"jkl",
            "6":"mno","7":"pqrs",
            "8":"tuv","9":"wxyz"
        }

        result=[""]

        for digit in digits:
            temp=[]

            for comb in result:
                for letter in mapping[digit]:
                    temp.append(comb+letter)

            result=temp

        return result