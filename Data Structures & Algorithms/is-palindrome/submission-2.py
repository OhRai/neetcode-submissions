class Solution:
    def isPalindrome(self, s: str) -> bool:
        newS = []
        for letter in s:
            if letter.isalnum():
                newS.append(letter)
        
        newS = ''.join(newS).lower()
        # print(newS)

        # 2 pointers method:
        left = 0
        right = len(newS) - 1
        mid = len(newS) // 2

        if len(newS) == 1:
            return True
        elif len(newS) == 2:
            return newS[0] == newS[1]
        else:
            print(newS)
            while (left <= mid) and (right >= mid):
                if newS[left] != newS[right]:
                    return False

                left += 1
                right -= 1

            return True

