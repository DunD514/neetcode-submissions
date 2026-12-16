class Solution:
    def isValid(self, s: str) -> bool:
        arr=[]
        if len(s)==1: 
            return False 
        open=['[','{','(']
        close=[']','}',')']
        pairs=['{}','[]','()'] 
        for i in s: 
            temp=[]
            if i in open: 
                arr.append(i)
            elif i in close and len(arr)>0: 
                temp.append(arr.pop(len(arr)-1))
                temp.append(i)
                if temp==["{","}"] or temp==["[","]"] or temp==['(',")"]: 
                    pass
                else: 
                    return False 
            else: 
                return False 
        if len(arr)==0: 
            return True 
        else: 
            return False







            

            
        