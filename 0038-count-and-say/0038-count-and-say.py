class Solution:
    def countAndSay(self, n: int) -> str:
        res = "1"
        
        for _ in range(2, n+1):
            temp = ""
            j = 0

            while j < len(res):
                cnt = 1
                while j + 1 < len(res) and res[j] == res[j+1]:
                    cnt += 1
                    j += 1
                temp += f"{cnt}{res[j]}"
                j += 1
            res = temp
        return res