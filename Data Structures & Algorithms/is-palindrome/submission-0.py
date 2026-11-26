class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.strip()
        s = s.replace(" ", "")
        s = s.lower()
        
        new_string=""
        for i in s:
            if(i.isalnum()):
                new_string += i
            else:
                continue
        print(new_string)


        for i in range(len(new_string)):
            
            x = new_string[i]
            y = new_string[-i-1]
            if(x!=y):
                return False
        return True

        