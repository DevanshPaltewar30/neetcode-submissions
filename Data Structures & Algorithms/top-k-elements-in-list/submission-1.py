class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count={}
        
        for i in nums:
            count[i]=count.get(i,0)+1
        outer=sorted(count,key=lambda x:count[x],reverse=True)
        return outer[:k]
            

        
        