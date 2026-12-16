class Solution:
    def isValid(self, s: str) -> bool:
        pair1=['[',']']
        pair2=['(',')']
        pair3=['{','}']
        open=['{','[','(']
        close=['}',']',')']
        arr=[]
        temp=[]
        if len(s)==1: 
            return False
        for i in s: 
            temp=[]
            if i in open: 
                arr.append(i)
            elif i in close and len(arr)>0: 
                temp.append(arr.pop(len(arr)-1))
                temp.append(i)
                if temp==pair1 or temp==pair2 or temp==pair3: 
                        pass
                else: 
                        return False
            else: 
                return False 
        if len(arr)==0: 
            return True 
        else: 
            return False 


            

            
        