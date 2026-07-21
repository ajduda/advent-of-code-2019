class Intcode:

    
    def __init__(self,code):
        if type(code) == type([]):
            self.code = code.copy()

        elif type(code) == type(""):
            # Create the code file from the string
            self.code = []
            for n in code.split(','):
                self.code.append(int(n)) 

        else:
            pass  # TODO: error on wrong type, maybe support other things than str and list
        
        self.pc = 0  # ye olde programme counter
        self.halted = False

    
    def step(self):
        opcode = self.code[self.pc]
        if opcode == 99:  # HALT
            self.halted = True
            return
        
        src1 = self.code[self.pc+1]
        src2 = self.code[self.pc+2]
        dest = self.code[self.pc+3]

        if opcode == 1:  # ADD
            self.code[dest] = self.code[src1] + self.code[src2]
        
        if opcode == 2:  # MUL
            self.code[dest] = self.code[src1] * self.code[src2]
        
        self.pc += 4

    
    def run(self):
        while not self.halted:
            self.step()
    

    def getCode(self):
        return self.code.copy()  # check if concurrent modification is possible, shallow copy for now

