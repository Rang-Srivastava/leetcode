class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        res=-1
        total=0
        left=0
        right=0
        mp={}
        n=len(fruits)
        while right < n:
            mp[fruits[right]] = mp.get(fruits[right], 0) + 1
            if len(mp) > 2:
                mp[fruits[left]] -= 1
                if mp[fruits[left]] == 0:
                    del mp[fruits[left]]
                left+=1
            else:
                intlen=right-left+1
                res=max(res,intlen)
            right+=1
        return res                
        