class Intcode:

    def __init__(self,code,inputs=[]):
        if type(code) == type({}):
            self.code = code.copy()
        elif type(code) == type(""):
            # Create the code file from the string
            self.code = {}
            i = 0
            for n in code.split(','):
                self.code[i] = int(n)
                i += 1
        elif type(code) == type([]):
            self.code = {}
            i = 0
            while i < len(code):
                self.code[i] = code[i]
                i += 1
        else:
            print("ERROR: Invalid type for intcode code")
            exit()

        if type(inputs) == type([]):
            self.inputQueue = inputs      
        elif type(inputs) == type(0):
            self.inputQueue = [inputs]
        else:
            print("ERROR: Invalid type for the input queue")
            exit()

        self.pc = 0  # ye olde programme counter
        self.halted = False
        self.outputQueue = []
        self.awaitingInputs = False
        self.relativeBase = 0

    

    def readIndex(self, idx):
        if idx in self.code:
            return self.code[idx]
        else:
            return 0


    def step(self):
        instruction = self.readIndex(self.pc)
        opcode = instruction % 100
        mode1 = instruction // 100 % 10
        mode2 = instruction // 1000 % 10
        mode3 = instruction // 10000

        if opcode == 99:  # HALT
            self.halted = True
            return

        # 1 parameter instructions
        if mode1 == 0:
            idx1 = self.readIndex(self.pc+1)
        if mode1 == 1:
            idx1 = self.pc+1
        if mode1 == 2:
            idx1 = self.readIndex(self.pc+1) + self.relativeBase

        if opcode == 3:  # INPUT
            if len(self.inputQueue) == 0:
                self.awaitingInputs = True
                return
            self.code[idx1] = self.inputQueue.pop(0)
            self.pc += 2
            return

        if opcode == 4:  # OUTPUT
            self.outputQueue.append(self.readIndex(idx1))
            self.pc += 2
            return

        if opcode == 9:  # ADJUST-RELATIVE-BASE
            self.relativeBase += self.readIndex(idx1)
            self.pc += 2
            return

        # 2 parameter instructions
        if mode2 == 0:
            idx2 = self.readIndex(self.pc+2)
        if mode2 == 1:
            idx2 = self.pc+2
        if mode2 == 2:
            idx2 = self.readIndex(self.pc+2) + self.relativeBase

        if opcode == 5:  # JUMP-IF-TRUE
            if self.readIndex(idx1) != 0:
                self.pc = self.readIndex(idx2)
            else:
                self.pc += 3
            return

        if opcode == 6:  # JUMP-IF-FALSE
            if self.readIndex(idx1) == 0:
                self.pc = self.readIndex(idx2)
            else:
                self.pc += 3
            return

        # 3 parameter instructions
        if mode3 == 0:
            idx3 = self.readIndex(self.pc+3)
        if mode3 == 1:
            idx3 = self.pc+3
        if mode3 == 2:
            idx3 = self.readIndex(self.pc+3) + self.relativeBase

        if opcode == 1:  # ADD
            self.code[idx3] = self.readIndex(idx1) + self.readIndex(idx2)
            self.pc += 4
            return
        
        if opcode == 2:  # MULTIPLY
            self.code[idx3] = self.readIndex(idx1) * self.readIndex(idx2)
            self.pc += 4       
            return 

        if opcode == 7:  # LESS THAN
            if self.readIndex(idx1) < self.readIndex(idx2):
                self.code[idx3] = 1
            else:
                self.code[idx3] = 0
            self.pc += 4
            return

        if opcode == 8:  # EQUALS
            if self.readIndex(idx1) == self.readIndex(idx2):
                self.code[idx3] = 1
            else:
                self.code[idx3] = 0
            self.pc += 4
            return

        print(f"ERROR: Invalid opcode, instruction was {instruction}")

    
    def run(self):
        while not self.halted and not self.awaitingInputs:
            self.step()    


    def getCode(self):
        return self.code.copy()


    def setCodeAtIndex(self,index,value):
        self.code[index] = value


    def addInputs(self, inputs):
        if type(inputs) == type(0):
            self.inputQueue.append(inputs)
        elif type(inputs) == type([]):
            self.inputQueue += inputs

        self.awaitingInputs = False


    def getOutputQueue(self):
        ret = self.outputQueue.copy()
        self.outputQueue = []
        return ret


    def getNextOutput(self):
        return self.outputQueue.pop(0)    


    def isAwaitingInputs(self):
        return self.awaitingInputs


    def isHalted(self):
        return self.halted