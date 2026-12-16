class MinStack:

        def __init__(self):
            self.stack=[]
            self.minstack=[]
            
        def push(self, val: int) -> None:
            self.stack.append(val)
            if len(self.minstack)==0: 
                self.minstack.append(val)
            else: 
                if self.minstack[-1]>=val: 
                    self.minstack.append(val)

        def pop(self) -> None:
            if len(self.stack)!=0:
                val=self.stack.pop(-1)
            if len(self.minstack)!=0 and val==self.minstack[-1] :
                self.minstack.pop(-1)
                
            

        def top(self) -> int:
            return self.stack[-1]
            return self.minstack[-1]
            
        def getMin(self) -> int:
            if len(self.minstack)==0: 
                return 0
            return self.minstack[-1]
            
