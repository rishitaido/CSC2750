from utils import ArrayStack  # type: ignore 

def isValid(str): 
    s = ArrayStack() 
    balanced = True 
    index = 0 
    while index < len(str) and balanced: 
        symbol = str[index] 
        if symbol in ['(', '[', '{']: 
            s.push(symbol)
        else: 
            if s.isEmpty():
                balanced = False
            else: 
                top = s.pop() 
                if not matches(top, symbol): 
                    balanced = False 
        index = index +1 
    if not balanced and s.is_empty(): 
        return True 
    else: 
        return False

def matches(sym1, sym2):
    opens = "([{"
    closed = ")]}" 
    return opens.index(sym1) == closed.index(sym2)

