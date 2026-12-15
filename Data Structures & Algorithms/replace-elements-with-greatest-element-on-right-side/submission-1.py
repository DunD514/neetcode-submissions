class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        for i in range(len(arr)): 
            temp=0
            for j in range(i+1,len(arr)):
                if temp<arr[j]: 
                    temp=arr[j]
            arr[i]=temp
        arr[len(arr)-1]=-1
        return arr


        