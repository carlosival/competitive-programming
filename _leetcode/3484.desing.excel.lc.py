class Spreadsheet:

    def __init__(self, rows: int):

        self.hashmap = {}    


    def evaluate(self, formula) -> int:

        x = ""
        y = ""
        plus = False
        
        for i in range(1, len(formula)):
            
            if formula[i] == "+":
                plus = True
                continue

            if plus:
                y+=formula[i]
            else:
                x+=formula[i] 
                    

            if x.isdigit(): 
                val_x = int(x) 
            else: 
                val_x = self.hashmap[x] if x in self.hashmap else 0

            if y.isdigit(): 
                val_y = int(y) 
            else:   
                val_y = self.hashmap[y] if y in self.hashmap else 0
            
        
            return val_x + val_y

    
    def setCell(self, cell: str, value: int) -> None:
        
        self.hashmap[cell] = value

    def resetCell(self, cell: str) -> None:

        self.hashmap[cell] = 0
        

    def getValue(self, formula: str) -> int:

        return self.evaluate(formula)
        


# Your Spreadsheet object will be instantiated and called as such:
# obj = Spreadsheet(rows)
# obj.setCell(cell,value)
# obj.resetCell(cell)
# param_3 = obj.getValue(formula)
        


