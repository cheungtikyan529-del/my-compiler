#人生苦短 我用python
#19:28 27/1/26

class program:
    def __init__(self):
        self.var = {}

    def repeat(self, text):
        lines = text.splitlines()
        for line in lines:
            print(line)
            (name, _, expr) = line.split(maxsplit=2)
            print(name, self.cal(expr))

    def cal(self, word):
        s = word.split()
        formula = []
        for i in s:
            if i.isdigit():formula.append(int(i))
            else:
                rhs = formula.pop()
                lhs = formula.pop()
                
                if i == "+":formula.append(lhs+rhs)
                elif i == '-':formula.append(lhs - rhs)
                elif i == "*":formula.append(lhs *rhs)
                elif i =="/":formula.append(lhs / rhs)
                    
                elif i == ">":
                    if lhs > rhs:formula.append("True")
                    else:formula.append("False")
                        
                elif i == ">=":
                    if lhs >= rhs:formula.append("True")
                    else:formula.append("False")
                        

                elif i == "<":
                    if lhs < rhs:formula.append("True")
                    else:formula.append("False")
                        
                elif i == "<=":
                    if lhs <= rhs:formula.append("True")
                    else:formula.append("False")
                        
                elif i == "==":
                    if lhs == rhs:formula.append("True")
                    else:formula.append("False")
                        
        return formula[0]

def bug(text):
    try:
        program().repeat(text)
    except IndexError:
        print("FomulaError:運算式錯誤")

with open(r"diy_compitle\text", "r", encoding="utf8") as file:
    text = file.read()
    bug(text)
