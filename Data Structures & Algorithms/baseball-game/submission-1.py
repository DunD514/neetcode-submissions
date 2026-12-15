class Solution:
    def calPoints(self, operations: List[str]) -> int: 
        top=-1
        arr=[0]*20
        for i in operations: 
            if i=="+":
                top=top+1
                arr[top]=arr[top-1]+arr[top-2]
            elif i=='D': 
                top=top+1
                arr[top]=arr[top-1]*2
            elif i=='C': 
                top=top-1
                arr[top+1]=0
            else: 
                top=top+1
                arr[top]=int(i)
        return sum(arr)
        

                 


                
        