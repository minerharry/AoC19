import math
import random
import numpy
import itertools
#import pygame
from abc import ABC, abstractmethod

class Problem1:
    def fuel_for_mass(self,mass):
        return int(mass/3)-2

    def iterative_fuel_for_mass(self,mass):
        currentMass = mass;
        cumulativeFuelMass = 0;
        while(currentMass > 0):
            currentMass = self.fuel_for_mass(currentMass);
            cumulativeFuelMass += max(currentMass,0);
        return cumulativeFuelMass;n
        
        
    def fuel_for_modules(self,modules):
        return sum([self.iterative_fuel_for_mass(module) for module in modules]);

    def fuel_from_file(self,filename):
        f=open(filename);
        lines = f.readlines();
        print([int(line.strip('\n')) for line in lines if line.strip('\n').isdigit()]);
        result = self.fuel_for_modules([int(line.strip('\n')) for line in lines if line.strip('\n').isdigit()]);
        f.close();
        return result;
        

#problem 2

class Problem2:
    def run_intcode(self,data):
        run_pointer = 0;
        while(data[run_pointer] != 99):
            opcode = data[run_pointer];
            input1 = data[data[run_pointer + 1]];
            input2 = data[data[run_pointer + 2]];
            outputIndex = data[run_pointer+3];
            output = 0;
            if (opcode == 1):
                output = input1 + input2;
            elif (opcode == 2):
                output = input1*input2;
            else:
                print(f"Bad data: {data}");
                raise ValueError(f"Error: invalid opcode {opcode} at position {run_pointer}");
            data[outputIndex] = output;
            run_pointer += 4;
    def do_gravity(self,noun,verb):
        if (noun < 0 or noun > 99):
            raise ValueError(f"Invalid noun {noun}: Noun and verb must be from 0 to 99 inclusive");
        if (verb < 0 or verb > 99):
            raise ValueError(f"Invalid verb {noun}: Noun and verb must be from 0 to 99 inclusive");

        program = [1,noun,verb,3,1,1,2,3,1,3,4,3,1,5,0,3,2,9,1,19,1,9,19,23,1,23,5,27,2,27,10,31,1,6,31,35,1,6,35,39,2,9,39,43,1,6,43,47,1,47,5,51,1,51,13,55,1,55,13,59,1,59,5,63,2,63,6,67,1,5,67,71,1,71,13,75,1,10,75,79,2,79,6,83,2,9,83,87,1,5,87,91,1,91,5,95,2,9,95,99,1,6,99,103,1,9,103,107,2,9,107,111,1,111,6,115,2,9,115,119,1,119,6,123,1,123,9,127,2,127,13,131,1,131,9,135,1,10,135,139,2,139,10,143,1,143,5,147,2,147,6,151,1,151,5,155,1,2,155,159,1,6,159,0,99,2,0,14,0];
        self.run_intcode(program);
        return program[0];

    def find_gravity_inputs(self,target):
        for i in range(100):
            for j in range(100):
                if self.do_gravity(i,j)==target:
                    return (i,j);

#Problem 3
class Problem3:

    #origin - tuple x,y
    #directions - array of tuples (direction,length) where direction is "u","l","r",or"d"
    #returns array of points containing all points the wire touches
    def traceLine(self,origin,directions):
        currentPos = origin;
        path = [origin];
        for (direction,distance) in directions:
            dx = 0;
            dy = 0;
            if (direction == 'u'):
                dy = 1;
            if (direction == 'd'):
                dy = -1;
            if (direction == 'r'):
                dx = 1;
            if (direction == 'l'):
                dx = -1;
            for i in range(distance):
                currentPos = (currentPos[0]+dx,currentPos[1]+dy);
                path.append(currentPos);
        return path;

    #takes two arrays of points, returns intersections (overlaps)
    def findIntersections(self,path1,path2):
        s1 = set(path1);
        s2 = set(path2);
        return (list(s1.intersection(s2)))

    def taxDistance(self,p1,p2):
        return (abs(p1[0]-p2[0])+abs(p1[1]-p2[1]));

    def pathDistance(self,path,point):
        return path.index(point);

    def findClosestDistance(self,points,path1,path2):
        return min([self.pathDistance(path1,point)+self.pathDistance(path2,point) for point in points]);

    def findClosestIntersection(self,origin,path1,path2):
        intersections = (self.findIntersections(path1,path2));
        intersections.remove(origin);
        return self.findClosestDistance(intersections,path1,path2);

    def findClosestIntersectionFromDirections(self,origin,dir1,dir2):
        return self.findClosestIntersection(origin,self.traceLine(origin,dir1),self.traceLine(origin,dir2));

    def parseDirections(self,directionString):
        dirs = directionString.split(',');
        return [(direction[0].lower(),int(direction[1:])) for direction in dirs if len(direction) >= 2]

#Problem 4
class Problem4:

    def choose(self,n,k):
        return (math.factorial(n))/(math.factorial(k))/(math.factorial(n-k));

    def starBar(self,stars,types):
        return self.choose(stars+types-1,types-1);

            
    def starBarDumbMethod(self,space,depth,index=0):
        if (space == 1):
            return 1;
        if (depth == 1):
            return 1;
        result = 0;
        for i in range(space):
            result += self.starBarDumbMethod(space-i,depth-1,index=index+i+1);
        return result;

    def starBarDumbMethodInRange(self,space,depth,low,high,index=0,maxStars=None,accNumber=None,generatedPasswords = []):
        if (maxStars is None):
            maxStars = space;
        if (accNumber is None):
            accNumber = [0 for i in high];
        #print(f"method called with parameters space: {space}, depth: {depth}, index: {index}, accNumber: {accNumber}");
        if (space <= 1):
            #print("end found: out of space");
            if (maxStars is not None) and not (2 in accNumber):
                #print("zeroed");
                return 0;
            #print(f"output number: {self.digitsToNumber(accNumber)}");
            if generatedPasswords is not None:
                self.starBarPasses.append(self.digitsToNumber(accNumber));
            return 1;
        if (depth >= len(low)-1):
            #print("end found: out of bars");
            accNumber[depth] = space-1;
            if (maxStars is not None) and not (2 in accNumber):
                #print("zeroed");
                return 0;
            if generatedPasswords is not None:
                self.starBarPasses.append(self.digitsToNumber(accNumber));
                                                                                
            #print(f"output number: {self.digitsToNumber(accNumber)}");
            return 1;
        result = 0;

        lowAcc = low[0:depth+1];
        highAcc = high[0:depth+1];
        start = (sum([i for i in highAcc])-index+depth);
        end = (sum([i for i in lowAcc])-index+depth+1);
        #print(f"start: {start}");
        #print(f"end: {end}");
        limits = (max(start,0),min(end,space));
        thing = range(limits[0],limits[1]);
        #print(f"used limits: {list(thing)}");
        for i in range(limits[0],limits[1]):
            #print("num chosen: " + str(i));
            tempNumber = accNumber.copy();
            tempNumber[depth] = i;
            newLow = low;
            newHigh = high;
            if (i < limits[1]-1):
                newLow = [(sum(low) if (j == 0) else 0) for j in range(len(low))];
                #print(f"Higher than low! newLow: {newLow}");
            if (i > limits[0]):
                newHigh = [(sum(high) if (j==0) else 0) for j in range(len(low),0,-1)];
                #print(f"Lower than high! newHigh: {newHigh}");
            result += self.starBarDumbMethodInRange(space-i,depth+1,newLow,newHigh,index=index+i+1,maxStars=maxStars,accNumber = tempNumber);
        return result;
    

    def getAllStarBarPasses(self,num1,num2,maxStars=None):
        self.starBarPasses = [];
        self.getPasswordsInRange(num1,num2,maxStars=maxStars);
        return self.starBarPasses;
    
    def getPasswordsInRange(self,num1,num2,maxStars=None):

        self.starBarPasses = [];


        num1Digits = self.digitBasedNumber(self.roundToOrdered(num1,1),len(str(num2)));
        num2Digits = self.digitBasedNumber(self.roundToOrdered(num2,-1));

        return self.starBarDumbMethodInRange(len(str(num2))+1,0,num1Digits,num2Digits,maxStars=maxStars,generatedPasswords=[]);

    def getRepeatPasswordsInRange(self,num1,num2):
        self.starBarPasses = [];

        return self.getPasswordsInRange(num1,num2) - self.getPasswordsInRange(num1,num2,maxStars=1);
            

    def roundToOrdered(self,number,direction):
        if (len(str(number)) <= 1):
            return number;
        for i in range(len(str(number))-1):
            if (int(str(number)[i+1]) < int(str(number)[i])):
                if (direction == -1):
                    output = str(number)[0:i];
                    output += str(int(str(number)[i])-1);
                    output += (str(10**(len(str(number))-i-1)-1)) if i < len(str(number))-1 else "";
                    return int(output);
                else:
                    output = str(number)[0:i];
                    output += "".join([str(number)[i] for j in range(len(str(number))-i)]);
                    return int(output);
        return number;

    def digitBasedNumber(self,number,length=None):
        digits = []
        
        for i in range(10):
            digits.append(str(number).count(str(i)));
        if (length != None and len(str(number)) < length):
            digits[0] += length-len(str(number));
        return digits;

    def digitsToNumber(self,digits):
        output = "";
        #print(digits);
        for i in range(10):
            output += "".join([str(i) for j in range(digits[i])]);
        return int(output);

    def isValidatePassword(self,number):
        for i in range(len(str(number))-1):
            if (int(str(number)[i+1]) < int(str(number)[i])):
                return False;
        return max(self.digitBasedNumber(number))==1;

    def getPasswordsInRangeIdiotMethod(self,num1,num2):
        acc = 0;
        generatedPasswords = [];
        for i in range(num1,num2):
            if (self.isValidatePassword(i)):
                acc += 1;
                generatedPasswords.append(i);
        self.idiotPasses = generatedPasswords;
        return acc;
            
#problem 5
class Problem5:
    def run_intcode(self,data):
        run_pointer = 0;
        paramListMap = [3,3,1,1,2,2,3,3];
        while(True):
            instruction = "00" + str(data[run_pointer]);
            opcode = int(instruction[-2:]);
            if (opcode == 99):
                return;
            paramModes = instruction[-3::-1];

            #print(data[data[run_pointer]]);
            opcode_return = self.run_opcode(opcode,data,[(data[run_pointer+i+1],int(paramModes[i]) if i < len(paramModes) else 0) for i in range(paramListMap[opcode-1])]);

            if (opcode_return is not None):
                if (opcode_return[0] == 'setpointer'):
                    run_pointer = opcode_return[1] - paramListMap[opcode-1] - 1;
                elif (opcode_return[0] == 'bad_opcode'):
                    print(f"Bad data: {data}");
                    raise ValueError(f"Error: invalid opcode {opcode} at position {run_pointer}");
            run_pointer += paramListMap[opcode-1]+1;

    def run_opcode(self,opcode,data,inputs):
        #print(f"opcode {opcode} run with inputs {inputs}, with background data: {data}");
        if (opcode == 1):
            data[inputs[2][0]] = self.get_moded_param(inputs[1],data) + self.get_moded_param(inputs[0],data);
        elif (opcode == 2):
            data[inputs[2][0]] = self.get_moded_param(inputs[1],data)*self.get_moded_param(inputs[0],data);
        elif (opcode == 3):
            data[inputs[0][0]] = int(input("please enter input: "));
        elif (opcode == 4):
            print(self.get_moded_param(inputs[0],data));
        elif (opcode == 5):
            if (self.get_moded_param(inputs[0],data) != 0):
                return ("setpointer",self.get_moded_param(inputs[1],data));
        elif (opcode == 6):
            if (self.get_moded_param(inputs[0],data) == 0):
                return ("setpointer",self.get_moded_param(inputs[1],data));
        elif (opcode == 7):
            if (self.get_moded_param(inputs[0],data) < self.get_moded_param(inputs[1],data)):
                data[inputs[2][0]] = 1;
            else:
                data[inputs[2][0]] = 0;
        elif (opcode == 8):
            if (self.get_moded_param(inputs[0],data) == self.get_moded_param(inputs[1],data)):
                data[inputs[2][0]] = 1;
            else:
                data[inputs[2][0]] = 0;
        else:
            return ("bad_opcode");
        return ('success');

    def get_moded_param(self,moded_param,data):
        if (moded_param[1] == 0):
            return data[moded_param[0]];
        else:
            return moded_param[0];

#problem6
class Problem6:
    def parseOrbits(self,inputList):
        orbitList = {};
        for orbitString in inputList:
            splitList = orbitString.split(")");
            center = splitList[0];
            outside = splitList[1];
            if (center not in orbitList):
                orbitList[center] = None;
            orbitList[outside] = center;
        return orbitList;

    def findFirstCommonBody(self,orbitChain1,orbitChain2):

        for i in orbitChain1:
            if i in orbitChain2:
                return i;
        return None;
        
    def fillOutOrbits(self,centerList):
        outputList = {};
        acc = 0;
        for outside in centerList.keys():

            outputList[outside] = self.getSubOrbits(outside,centerList);
            acc += len(outputList[outside]);


        print(acc);
        return outputList;
    
        

    def getSubOrbits(self,center,centerList):
        return ([centerList[center]] + self.getSubOrbits(centerList[center],centerList)) if centerList[center] is not None else [];

#problem 7

class IntcodeInterface(ABC):
    @abstractmethod
    def output(self,output):
        pass;

    @abstractmethod
    def input(self):
        return 0;

class IntcodeHumanInterface(IntcodeInterface):
    def output(self,output):
        print(f"Intcode output: {output}");

    def input(self):
        return int(input("Please enter input: "));

class IntcodeFunctionInterface(IntcodeInterface):

    def __init__(self,inFunc,outFunc):
        self.inFunc = inFunc;
        self.outFunc = outFunc;

    def output(self,output):
        self.outFunc(output);

    def input(self):
        return self.inFunc();
class IntcodeBufferInterface(IntcodeInterface):

    def __init__(self,inputs):
        self.inputs = inputs;
        self.outputs = [];

    def output(self,output):
        self.outputs.append(output);

    def input(self):
        #print(self.inputs);
        out = self.inputs[0];
        self.inputs = self.inputs[1:];
        return out;

class IntcodeFeedbackInterface(IntcodeInterface):

    def __init__(self,inputs,runner):
        self.inputs = inputs;
        self.runner = runner;

    def output(self,output):
        #print("output");
        self.runner.recieveOutput(output);

    def input(self):
        #print("input");
        out = self.inputs[0];
        self.inputs = self.inputs[1:];
        return out;

    def addInput(self,inputToAdd):
        self.inputs.append(inputToAdd);

class IntcodeFeedbackRunner:

    def __init__(self,code):
        self.source_code = code;
        self.amp_data = [];
        self.amp_interfaces = [];
        self.amp_computers = [];
        self.current_amp = 0;
        self.lastOutput = 0;

    def testAllFeedbacks(self):
        orders = itertools.permutations([5,6,7,8,9]);
        vals = [];
        orderList = [];
        for order in orders:
            orderList.append(order);
            vals.append(self.runFeedback(list(order)));
        maxOrder = orderList[vals.index(max(vals))];
        print(f"best order: {maxOrder}");
        return max(vals);

    def runFeedback(self,phases):
        self.current_amp = 0;
        self.lastOutput = 0;
        self.amp_data = [self.source_code.copy() for i in range(5)];
        self.amp_computers = [IntcodeComputer() for i in range(5)];
        self.amp_interfaces = [IntcodeFeedbackInterface([phases[i]],self) for i in range(5)];
        self.amp_interfaces[self.current_amp].addInput(self.lastOutput);
        for i in range(5):
            self.amp_computers[i].start_program(self.amp_data[i]);

        while(self.amp_computers[self.current_amp].isRunning):
            self.amp_computers[self.current_amp].step_intcode(interface=self.amp_interfaces[self.current_amp]);

        return self.lastOutput;

    def recieveOutput(self,output):
        #print("output recieved");
        self.current_amp = (self.current_amp+1)%5;
        self.lastOutput = output;
        self.amp_interfaces[self.current_amp].addInput(self.lastOutput);
        

class IntcodeComputer:
    def __init__(self):
        self.paramListMap = [3,3,1,1,2,2,3,3,1];
        self.isRunning = False;
        self.relBase = 0;

    def run_intcode(self,data,interface=IntcodeHumanInterface(),inputs=None):
        if inputs is not None and type(interface) is IntcodeHumanInterface:
            interface = IntcodeBufferInterface(inputs);
            
        self.start_program(data);
        while(True):
            instruction = "00" + str(self.data[self.run_pointer]);
            opcode = int(instruction[-2:]);
            if (opcode == 99):
                self.isRunning = False;
                return self.data;
            paramModes = instruction[-3::-1];

            #print(data[data[run_pointer]]);
            opcode_return = self.run_opcode(opcode,[(self.data[self.run_pointer+i+1],int(paramModes[i]) if i < len(paramModes) else 0) for i in range(self.paramListMap[opcode-1])],interface);

            if (opcode_return is not None):
                if (opcode_return[0] == 'setpointer'):
                    self.run_pointer = opcode_return[1] - self.paramListMap[opcode-1] - 1;
                elif (opcode_return[0] == 'bad_opcode'):
                    print(f"Bad data: {self.data}");
                    raise ValueError(f"Error: invalid opcode {opcode} at position {run_pointer}");
            self.run_pointer += self.paramListMap[opcode-1]+1;

    

    def step_intcode(self,interface=IntcodeHumanInterface()):
        if not self.isRunning:
            raise RuntimeError("Attempted to step intcode computer while not running");
        instruction = "00" + str(self.data[self.run_pointer]);
        opcode = int(instruction[-2:]);
        if (opcode == 99):
            self.isRunning = False;
            return False;
        paramModes = instruction[-3::-1];

        #print(data[data[run_pointer]]);
        opcode_return = self.run_opcode(opcode,[(self.data[self.run_pointer+i+1],int(paramModes[i]) if i < len(paramModes) else 0) for i in range(self.paramListMap[opcode-1])],interface);

        if (opcode_return is not None):
            if (opcode_return[0] == 'setpointer'):
                self.run_pointer = opcode_return[1] - self.paramListMap[opcode-1] - 1;
            elif (opcode_return[0] == 'bad_opcode'):
                print(f"Bad data: {self.data}");
                raise ValueError(f"Error: invalid opcode {opcode} at position {run_pointer}");
        self.run_pointer += self.paramListMap[opcode-1]+1;
        return True;
        

        
    def run_opcode(self,opcode,inputs,interface):
        #print(f"opcode {opcode} run with inputs {inputs}, with background data: {self.data}");
        if (opcode == 1):
            self.setDataAtIndex(inputs[2][0] + (self.relBase if inputs[2][1] == 2 else 0), self.get_moded_param(inputs[1]) + self.get_moded_param(inputs[0]));
        elif (opcode == 2):
            self.setDataAtIndex(inputs[2][0] + (self.relBase if inputs[2][1] == 2 else 0), self.get_moded_param(inputs[1])*self.get_moded_param(inputs[0]));
        elif (opcode == 3):
            self.setDataAtIndex(inputs[0][0] + (self.relBase if inputs[0][1] == 2 else 0), interface.input());
        elif (opcode == 4):
            interface.output(self.get_moded_param(inputs[0]));
        elif (opcode == 5):
            if (self.get_moded_param(inputs[0]) != 0):
                return ("setpointer",self.get_moded_param(inputs[1]));
        elif (opcode == 6):
            if (self.get_moded_param(inputs[0]) == 0):
                return ("setpointer",self.get_moded_param(inputs[1]));
        elif (opcode == 7):
            if (self.get_moded_param(inputs[0]) < self.get_moded_param(inputs[1])):
                self.setDataAtIndex(inputs[2][0] + (self.relBase if inputs[2][1] == 2 else 0), 1);
            else:
                self.setDataAtIndex(inputs[2][0] + (self.relBase if inputs[2][1] == 2 else 0), 0);
        elif (opcode == 8):
            if (self.get_moded_param(inputs[0]) == self.get_moded_param(inputs[1])):
                self.setDataAtIndex(inputs[2][0] + (self.relBase if inputs[2][1] == 2 else 0), 1);
            else:
                self.setDataAtIndex(inputs[2][0] + (self.relBase if inputs[2][1] == 2 else 0), 0);
        elif (opcode == 9):
            self.relBase += (self.get_moded_param(inputs[0]));
        else:
            return ("bad_opcode");
        return ('success');
    
    def start_program(self,data):
        self.data = data;
        self.run_pointer = 0;
        self.relBase = 0;
        self.isRunning = True;

    def get_moded_param(self,moded_param):
        if (moded_param[1] == 0):
            return self.getDataAtIndex(moded_param[0]);
        elif (moded_param[1] == 1):
            return moded_param[0];
        elif (moded_param[1] == 2):
            return self.getDataAtIndex(moded_param[0]+self.relBase);
        return None;

    def getDataAtIndex(self,index):
        if len(self.data) <= index:
            self.padDataForIndex(index);
        return self.data[index];

    def setDataAtIndex(self,index,val):
        if len(self.data) <= index:
            self.padDataForIndex(index);
        self.data[index] = val;

    def padDataForIndex(self,index):
        
        [self.data.append(0) for i in range(index-len(self.data)+10)];
 
class Problem7:
    def run_intcode(self,data,interface=IntcodeHumanInterface()):
        run_pointer = 0;
        paramListMap = [3,3,1,1,2,2,3,3];
        while(True):
            instruction = "00" + str(data[run_pointer]);
            opcode = int(instruction[-2:]);
            if (opcode == 99):
                return;
            paramModes = instruction[-3::-1];

            #print(data[data[run_pointer]]);
            opcode_return = self.run_opcode(opcode,data,[(data[run_pointer+i+1],int(paramModes[i]) if i < len(paramModes) else 0) for i in range(paramListMap[opcode-1])],interface);

            if (opcode_return is not None):
                if (opcode_return[0] == 'setpointer'):
                    run_pointer = opcode_return[1] - paramListMap[opcode-1] - 1;
                elif (opcode_return[0] == 'bad_opcode'):
                    print(f"Bad data: {data}");
                    raise ValueError(f"Error: invalid opcode {opcode} at position {run_pointer}");
            run_pointer += paramListMap[opcode-1]+1;

    def run_opcode(self,opcode,data,inputs,interface):
        #print(f"opcode {opcode} run with inputs {inputs}, with background data: {data}");
        if (opcode == 1):
            data[inputs[2][0]] = self.get_moded_param(inputs[1],data) + self.get_moded_param(inputs[0],data);
        elif (opcode == 2):
            data[inputs[2][0]] = self.get_moded_param(inputs[1],data)*self.get_moded_param(inputs[0],data);
        elif (opcode == 3):
            data[inputs[0][0]] = interface.input();
        elif (opcode == 4):
            interface.output(self.get_moded_param(inputs[0],data));
        elif (opcode == 5):
            if (self.get_moded_param(inputs[0],data) != 0):
                return ("setpointer",self.get_moded_param(inputs[1],data));
        elif (opcode == 6):
            if (self.get_moded_param(inputs[0],data) == 0):
                return ("setpointer",self.get_moded_param(inputs[1],data));
        elif (opcode == 7):
            if (self.get_moded_param(inputs[0],data) < self.get_moded_param(inputs[1],data)):
                data[inputs[2][0]] = 1;
            else:
                data[inputs[2][0]] = 0;
        elif (opcode == 8):
            if (self.get_moded_param(inputs[0],data) == self.get_moded_param(inputs[1],data)):
                data[inputs[2][0]] = 1;
            else:
                data[inputs[2][0]] = 0;
        else:
            return ("bad_opcode");
        return ('success');

    def test_amplifiers(self,source_code):
        orders = itertools.permutations([0,1,2,3,4]);
        vals = [];
        orderList = [];
        for order in orders:
            orderList.append(order);
            #print(f"Testing order {order} on amplifiers...");
            val = self.run_intcode_inputs(source_code.copy(),order[0],0)[0];
            #print(f"Output: {val}");
            val = self.run_intcode_inputs(source_code.copy(),order[1],val)[0];
            #print(f"Output: {val}");
            val = self.run_intcode_inputs(source_code.copy(),order[2],val)[0];
            #print(f"Output: {val}");
            val = self.run_intcode_inputs(source_code.copy(),order[3],val)[0];
            #print(f"Output: {val}");
            val = self.run_intcode_inputs(source_code.copy(),order[4],val)[0];
            #print(f"Output: {val}");
            vals.append(val);
        maxOrder = orderList[vals.index(max(vals))];
        print(f"best order: {maxOrder}");
        return max(vals);

    def run_intcode_inputs(self,data,*inputs):
        interface = IntcodeBufferInterface(list(inputs));
        self.run_intcode(data,interface=interface);
        return interface.outputs;
            

    
    def get_moded_param(self,moded_param,data):
        if (moded_param[1] == 0):
            return data[moded_param[0]];
        else:
            return moded_param[0];

    
#problem 8


class Problem8:

    def dimensionalizeLinear(self,inputs,shape):
        #initial/backup escape
        if len(shape) == 0:
            return inputs;

        result = [];
        while (len(inputs) > 0):
            result.append(inputs[0:shape[0]]);
            inputs = inputs[shape[0]:];
        #main escape
        if len(shape) == 1:
            return result;
        return self.dimensionalizeLinear(result,shape[1:]);

    def collapseLayers(self,layers):
        result = [[0 for i in range(len(layers[0][0]))] for j in range(len(layers[0]))];
        print(result);
        print(layers[0]);
        for layer in layers[::-1]:
            for i in range(len(layer)):
                for j in range(len(layer[i])):
                    if (layer[i][j] != '2'):
                        result[i][j] = int(layer[i][j]);
        return result;


#problem10
class Problem10:
    def parseInput(self,filename):
        f = open(filename);
        lines = [line.strip() for line in f.readlines()];
        f.close();
        return [[0 if lines[i][j] == "." else 1 for i in range(len(lines))] for j in range(len(lines[0]))];


    #radius in taxicab distance
    def getRing(self,pos,radius,array):
        resultIndices = [[radius,0],[-radius,0],[0,radius],[0,-radius]];
        for i in range(1,radius):
            resultIndices.append([i,radius-i]);
            resultIndices.append([-i,radius-i]);
            resultIndices.append([i,i-radius]);
            resultIndices.append([-i,i-radius]);
        d1 = len(array); d2 = len(array[0]);
        return dict([((ind[0],ind[1]),array[pos[0]+ind[0]][pos[1]+ind[1]]) for ind in resultIndices if 0 <= pos[0]+ind[0] and pos[0]+ind[0] < d1 and 0 <= pos[1]+ind[1] and pos[1]+ind[1] < d2]);

    def setDiagonal(self,center,direction,array,value,mask=None,limit=None):
        result = [];
        pos = center.copy();
        pos[0] += direction[0]; pos[1] += direction[1];
        numChanged = 0;
        #print(f'checking dir {direction}');
        while pos[0] in range(len(array)) and pos[1] in range(len(array[0])) and (limit is None or numChanged < limit):
            
            if mask is None or array[pos[0]][pos[1]] == mask:
                #print(f'Hit!');
                array[pos[0]][pos[1]] = value;
                result.append([pos[0],pos[1]]);
                numChanged += 1;
            pos[0] += direction[0]; pos[1] += direction[1];
        return result;


    def simplifyDir(self,direction):
        gcd = math.gcd(direction[0],direction[1]);
        return [int(direction[0]/gcd),int(direction[1]/gcd)];

    def sortCWUp(self,coords):
        result = coords.copy();
        result.sort(key=(lambda coord : (math.atan2(coord[1],coord[0])+math.pi*5/2)%(math.pi*2)));
        return result;

    def vaporizedNum(self,pos,asteroids,num):
        allDirs = [];
        workingTeroids = [line.copy() for line in asteroids];
        workingTeroids[pos[0]][pos[1]] = 2;
        radius = 1;
        cornerDist = max(pos[0],len(asteroids)-pos[0])+max(pos[1],len(asteroids[0])-pos[1]);
        while radius <= cornerDist:
            ring = self.getRing(pos,radius,workingTeroids);
            for (ind,val) in ring.items():
                if val == 1:
                    allDirs.append(self.simplifyDir(ind));
                    self.setDiagonal(pos,self.simplifyDir(ind),workingTeroids,-1,mask=1);
                    workingTeroids[pos[0]+ind[0]][pos[1]+ind[1]] = 1;
            radius += 1;

        workingTeroids = [line.copy() for line in asteroids];
        workingTeroids[pos[0]][pos[1]] = 2;
        numPloded = 0;
        activeDirs = self.sortCWUp(allDirs)
        while len(activeDirs) > 0:
            emptyDirs = [];
            for direction in activeDirs:
                explosionPos = self.setDiagonal(pos,direction,workingTeroids,-numPloded-1,mask=1,limit=1);
                if len(explosionPos) > 0:
                    numPloded += 1;
                    if numPloded == num:
                        return explosionPos;
                    #print(f'boom! boom count: {numPloded}');
                else:
                    emptyDirs.append(direction);
                    #print('fizzle; no hit in direction');
            for direction in emptyDirs:
                activeDirs.remove(direction);
        return None;

    def explodeAsteroids(self,pos,asteroids):
        allDirs = [];
        workingTeroids = [line.copy() for line in asteroids];
        workingTeroids[pos[0]][pos[1]] = 2;
        radius = 1;
        cornerDist = max(pos[0],len(asteroids)-pos[0])+max(pos[1],len(asteroids[0])-pos[1]);
        while radius <= cornerDist:
            ring = self.getRing(pos,radius,workingTeroids);
            for (ind,val) in ring.items():
                if val == 1:
                    allDirs.append(self.simplifyDir(ind));
                    self.setDiagonal(pos,self.simplifyDir(ind),workingTeroids,-1,mask=1);
                    workingTeroids[pos[0]+ind[0]][pos[1]+ind[1]] = 1;
            radius += 1;

        workingTeroids = [line.copy() for line in asteroids];
        workingTeroids[pos[0]][pos[1]] = 2;
        numPloded = 0;
        activeDirs = self.sortCWUp(allDirs)
        while len(activeDirs) > 0:
            emptyDirs = [];
            for direction in activeDirs:
                explosionPos = self.setDiagonal(pos,direction,workingTeroids,-numPloded-1,mask=1,limit=1);
                if len(explosionPos) > 0:
                    numPloded += 1;
                    #print(f'boom! boom count: {numPloded}');
                else:
                    emptyDirs.append(direction);
                    #print('fizzle; no hit in direction');
            for direction in emptyDirs:
                activeDirs.remove(direction);
        return workingTeroids;


    
    def inSight(self,pos,asteroids):
        result = [];
        workingTeroids = [line.copy() for line in asteroids];
        workingTeroids[pos[0]][pos[1]] = 2;
        radius = 1;
        cornerDist = max(pos[0],len(asteroids)-pos[0])+max(pos[1],len(asteroids[0])-pos[1]);
        while radius <= cornerDist:
            ring = self.getRing(pos,radius,workingTeroids);
            for (ind,val) in ring.items():
                if val == 1:
                    result.append(ind);
                    self.setDiagonal(pos,self.simplifyDir(ind),workingTeroids,-1,mask=1);
                    workingTeroids[pos[0]+ind[0]][pos[1]+ind[1]] = 1;
                    
            radius += 1;
        return [len(result),workingTeroids];

    def maxSightest(self,asteroids):
        maxSight = [-1,'f'];
        maxPos = [];
        for i in range(len(asteroids)):
            for j in range(len(asteroids[i])):
                if asteroids[i][j] == 1:
                    sight = self.inSight([i,j],asteroids);
                    if sight[0] > maxSight[0]:
                        maxSight = sight;
                        maxPos = [i,j];
        mapping = {-1:'X',0:'.',1:'#',2:'O'};
        print('----asteroids----')
        print(asteroids[0]);
        [print(''.join([mapping[val] for val in line])) for line in asteroids]
        print('----workingTeroids----')
        [print(''.join([mapping[val] for val in line])) for line in maxSight[1]]
        print(maxPos);
        return maxSight;
    

#problem 11

class IntcodePainterInterface(IntcodeInterface):

    #dirs: 0 = up, 1 = right, 2 = down, 3 = left
    def __init__(self):
        self.robotDir = 0;
        self.robotPos = [0,0];
        self.panels = {(0,0):1};
        self.outputPolarity = 0;

    def input(self):
        if (tuple(self.robotPos) in self.panels):
            return self.panels[tuple(self.robotPos)];
        return 0;

    def output(self,output):
        if (self.outputPolarity == 0):
            self.panels[tuple(self.robotPos)] = output;
        else:
            self.robotDir = (self.robotDir + 4 + (output*2-1))%4;
            self.moveForward();
        self.outputPolarity += 1;
        self.outputPolarity %= 2;

    def moveForward(self):
        if (self.robotDir == 0):
            self.robotPos[1] -= 1;

        elif (self.robotDir == 1):
            self.robotPos[0] += 1;

        elif (self.robotDir == 2):
            self.robotPos[1] += 1;

        elif (self.robotDir == 3):
            self.robotPos[0] -= 1;
            

#problem 12
class Moon:
    def __init__(self,pos,vel=[0,0,0]):
        self.pos = pos;
        self.vel = vel.copy();

    def tickPos(self):
        for i in range(3):
            self.pos[i] += self.vel[i];

    def getEnergy(self):
        return self.getPotentialEnergy() * self.getKineticEnergy();

    def getPotentialEnergy(self):
        return sum([abs(self.pos[i]) for i in range(3)]);

    def getKineticEnergy(self):
        return sum([abs(self.vel[i]) for i in range(3)]);

    def __str__(self):
        return f"Pos: {self.pos}, Vel: {self.vel}";

    def __eq__(self,other):
        return self.pos == other.pos and self.vel == other.vel;
        
class Problem12:

    def main(self):
        moons = [Moon([-7,-1,6]),Moon([6,-9,-9]),Moon([-12,2,-7]),Moon([4,-17,-12])];
        moons2 = [Moon([-7,-1,6]),Moon([6,-9,-9]),Moon([-12,2,-7]),Moon([4,-17,-12])];

        #moons = [Moon([-1,0,2]),Moon([2,-10,-7]),Moon([4,-8,8]),Moon([3,5,-1])];
        p = Problem12(moons.copy());
        p.timeStep();
        p2 = Problem12(moons2.copy());
        while p != p2:
            p.timeStep();
        print(p.time);
        
    
    def __init__(self,moons=None):
        self.moons = moons;
        self.time = 0;

    def getMoonInfo(self):
        result = "";
        for moon in self.moons:
            result += str(moon) + "\n";
        return result;

    def __eq__(self,other):
        for i in range(len(self.moons)):
            if self.moons[i] != other.moons[i]:
                return False;
        return True;

    def timeStep(self):
        self.applyGravity();
        self.tickPositions();
        self.time += 1;

    def tickPositions(self):
        for moon in self.moons:
            moon.tickPos();

    def applyGravity(self):
        for i in range(len(self.moons)-1):
            for j in range(i+1,len(self.moons)):
                self.pairGravity(self.moons[i],self.moons[j]);

    def sign(self,num):
        if num > 0:
            return 1;
        if num < 0:
            return -1;
        return 0;
    

    def pairGravity(self,m1,m2):
        for i in range(3):
            inc = self.sign(m1.pos[i]-m2.pos[i]);
            m1.vel[i] -= inc;
            m2.vel[i] += inc;

    def getEnergy(self):
        return sum([moon.getEnergy() for moon in self.moons]);

#problem 13
class IntcadeInterface(IntcodeInterface):

    def __init__(self):
        self.scale = 20;
        pygame.init();
        self.board = [[0 for i in range(20)] for j in range(40)];
        self.screen = pygame.display.set_mode([40*self.scale,25*self.scale],flags=pygame.RESIZABLE);
        pygame.display.set_caption('Intcade');

        self.background = pygame.Surface(self.screen.get_size())
        self.background = self.background.convert()
        self.background.fill((0, 0, 0))

        self.screen.blit(self.background, (0, 0))
        pygame.display.flip()

        self.outputPolarity = 0;
        self.inputBuffer = [];

        self.tile_colors = [(0,0,0),(160,70,50),(0,0,255),(255,102,255),(255,0,0)]
        self.score = 0;
        self.ballX = None;
        self.paddleX = None;
        
        self.clock = pygame.time.Clock();

    def input(self):
        self.clock.tick(60);
        pygame.event.pump()
        keysDown = pygame.key.get_pressed();
        if (self.ballX is not None and self.paddleX is not None):
            return numpy.sign(self.ballX-self.paddleX);
        return 0;
        #return (-1 if (keysDown[pygame.K_LEFT] or keysDown[pygame.K_a]) else 0) + (1 if (keysDown[pygame.K_RIGHT] or keysDown[pygame.K_d]) else 0);
    

    def output(self,output):
        self.inputBuffer.append(output);
        self.outputPolarity += 1;
        if (self.outputPolarity >= 3):
            if (self.inputBuffer[0] == -1 and self.inputBuffer[1] == 0):
                self.score = self.inputBuffer[2];
                self.put_score();
            else:
                if (self.inputBuffer[2] == 4):
                    self.ballX = self.inputBuffer[0];
                if (self.inputBuffer[2] == 3):
                    self.paddleX = self.inputBuffer[0];
                self.put_tile();
            self.inputBuffer = [];
            self.outputPolarity = 0;

    def put_score(self):
        text = pygame.font.Font(None,self.scale*3).render(f"Score: {self.score}",True,(255,255,255),(0,0,0));
        self.background.blit(text,(self.scale,21*self.scale));
        self.screen.blit(self.background, (0, 0));
        pygame.display.flip();

    def put_tile(self):
        self.board[self.inputBuffer[0]][self.inputBuffer[1]] = self.inputBuffer[2];
        box = pygame.Rect(self.inputBuffer[0]*self.scale,self.inputBuffer[1]*self.scale,self.scale,self.scale);
        pygame.draw.rect(self.background,self.tile_colors[self.inputBuffer[2]],box);
        self.screen.blit(self.background, (0, 0));
        pygame.display.flip()


#problem 14
class Reaction:
    #all quantity tuples are (chemical, amount)
    def __init__(self,reagent_tuples,product_tuple):
        self.reagents = reagent_tuples;
        self.product = product_tuple;

    def __str__(self):
        return ''.join([str(reagent) for reagent in self.reagents]) + " => " + str(self.product);

    def __repr__(self):
        return str(self);

    @staticmethod
    def FromReactionString(inputString):
        eq = inputString.split('=>');
        reagents = eq[0];
        products = eq[1];
        reagent_tuples = [Reaction.ChemicalTupleFromString(pair) for pair in reagents.split(',')]
        product_tuple = Reaction.ChemicalTupleFromString(products);
        return Reaction(reagent_tuples,product_tuple);
        
    @staticmethod
    def ChemicalTupleFromString(string):
        string.strip();
        temp = string.split();
        num = temp[0];
        chem = temp[1];
        return (chem,int(num));

    def requiredInputs(self,outputQ):
        scale = int(math.ceil(outputQ/self.product[1]));
        return [(chem,amount*scale) for (chem,amount) in self.reagents];

    def leftoverProducts(self,outputQ):
        scale = int(math.ceil(outputQ/self.product[1]));
        return self.product[1]*scale-outputQ;

        
class Problem14:

    def __init__(self,filename):
        self.reactions = Problem14.parse_reactions(filename);
        self.reactionsMap = dict([(reaction.product[0],reaction) for reaction in self.reactions]);

    @staticmethod
    def main():
        p = Problem14('reactions.txt');
        print(p.reactions);
        ore = (p.ore_for_chemical('FUEL',1));
        ore_max = 1000000000000
        fuel = int(ore_max/ore);
        needed_ore = 0;
        while needed_ore < ore_max:
            needed_ore = p.ore_for_chemical('FUEL',fuel);
            print(needed_ore);
            #print(fuel);
            fuel += 10000000;
        while needed_ore > ore_max:
            needed_ore = p.ore_for_chemical('FUEL',fuel);
            print(needed_ore);
            #print(fuel);
            fuel -= 100000;
        while needed_ore < ore_max:
            needed_ore = p.ore_for_chemical('FUEL',fuel);
            print(needed_ore);
            #print(fuel);
            fuel += 100;
        while needed_ore > ore_max:
            needed_ore = p.ore_for_chemical('FUEL',fuel);
            print(needed_ore);
            #print(fuel);
            fuel -= 1;
        print(fuel + 1);

    @staticmethod
    def parse_reactions(filename):
        f = open(filename);
        lines = f.readlines();
        f.close();
        return [Reaction.FromReactionString(line.strip()) for line in lines];

    def reagents_for_chemical(self,chemical,amount):
        reaction = self.reactionsMap[chemical];
        return reaction.requiredInputs(amount);

    def leftover_products_for_chemical(self,chemical,amount):
        reaction = self.reactionsMap[chemical];
        return reaction.leftoverProducts(amount);

    def ore_for_chemical(self,chemical,amount,leftovers={}):
        if chemical == 'ORE':
            return amount;
        if chemical not in leftovers:
            leftovers[chemical] = 0;
        tempAmount = amount;
        amount -= min(leftovers[chemical],amount);
        leftovers[chemical] -= min(leftovers[chemical],tempAmount);
        
        reagents = self.reagents_for_chemical(chemical,amount);
        
        leftovers[chemical] += self.leftover_products_for_chemical(chemical,amount);
        return sum([self.ore_for_chemical(reagent,num,leftovers=leftovers) for (reagent,num) in reagents]);
        
        
    

#problem 15
class OxyCodInterface:
    def __init__(self):
        self.map = {(0,0):0};
        self.pos = [0,0];
        self.lastPos = [0,0];
        self.lastInput=-1;
        self.lastOutput=-1;
        self.navTarget = None;
        self.navPath = [];
        self.pointPath = [];
        self.prevNav = None;
        self.mapped = False;
        self.oxygenLocation = None;

        self.scale = 10;
        pygame.init();
        self.screen = pygame.display.set_mode(size=(self.scale*80,self.scale*80),flags=pygame.RESIZABLE);
        pygame.display.set_caption('maze');

        self.background = pygame.Surface(self.screen.get_size())
        self.background = self.background.convert()
        self.background.fill((100, 100, 100))

        self.screen.blit(self.background, (0, 0))
        pygame.display.flip()


    def input(self):
        #print(f"sending input from pos {self.pos}");
        if (self.getOffsetTuple(self.pos,2) not in self.map.keys()):
            self.lastInput = 2;
            self.clearNav();
        elif (self.getOffsetTuple(self.pos,1) not in self.map.keys()):
            self.lastInput = 1;
            self.clearNav();
        elif (self.getOffsetTuple(self.pos,4) not in self.map.keys()):
            self.lastInput = 4;
            self.clearNav();
        elif (self.getOffsetTuple(self.pos,3) not in self.map.keys()):
            self.lastInput = 3;
            self.clearNav();
        else:
            self.findUnexploredNav();
            #print("calculating nav");
            self.lastInput = self.navToTarget();
        #print(f"Direction chosen: {self.lastInput}");
        return self.lastInput;

    def clearNav(self):
        self.navTarget = None;
        self.navPath = [];
        self.pointPath = [];

    def navToTarget(self):
        if len(self.navPath) == 0:
            self.mapped = True;
            return 0;
        result = self.navPath.pop(0);
        if len(self.navPath) == 0:
            self.clearNav();
        return result;

    def findUnexploredNav(self):
        items = list(self.map.items());
        for (pos,thing) in items:
            if (thing == 0):
                neighbors = self.getNeighborsValues(pos);
                #print(neighbors);
                if None in neighbors:
                    self.navTarget = pos;
                    self.navPath = self.pathTo((self.navTarget[0],self.navTarget[1]),(self.pos[0],self.pos[1]));
                    #print(self.navPath);
                    return;

    def reconstructPath(self,cameFrom, current):
        total_path = [current];
        direction_path = [];
        while current in cameFrom.keys():
            newCurrent = cameFrom[current];
            total_path.insert(0,newCurrent);
            direction_path.append(self.getDir(current,newCurrent));
            current = newCurrent;
        #print(total_path);
        #self.pointPath = total_path;
        return direction_path;

    def getDir(self,start,end):
        for i in range(1,5):
            if self.getOffsetTuple(start,i) == tuple(end):
                return i;

    def pathTo(self,start,end):
        #print(f"Pathing from {start} to {end}");
        openSet = set();
        openSet.add(start);
        cameFrom = {};
        gScore = {};
        gScore[start] = 0;
        fScore = {};
        fScore[start] = self.dist(start,end);

        while len(openSet) > 0:
            blah = list(openSet);
            blah.sort(key=(lambda item : self.dist(item,end)));

            
                    
            current = min(openSet,key=(lambda item : self.dist(item,end)));
            #print(current);
            if current[0] == end[0] and current[1] == end[1]:
                return self.reconstructPath(cameFrom,current);
            openSet.remove(current);
            validNeighbors = [neigh for neigh in self.getNeighborsList(current) if ((neigh in self.map.keys()) and (self.map[neigh] is not 1))];
            #print(validNeighbors);
            for neighbor in validNeighbors:
                tentative_gScore = gScore[current] + 1;
                if neighbor not in gScore.keys() or tentative_gScore < gScore[neighbor]:
                    cameFrom[neighbor] = current;
                    gScore[neighbor] = tentative_gScore;
                    fScore[neighbor] = gScore[neighbor] + self.dist(neighbor,end);
                    if neighbor not in openSet:
                        openSet.add(neighbor);
        return None;

    def findLongestPath(self,start):
        openSet = set();
        openSet.add(start);
        cameFrom = {};
        gScore = {};
        gScore[start] = 0;
        fScore = {};
        fScore[start] = 0;

        while len(openSet) > 0:
            current = max(openSet,key=(lambda item : self.dist(item,start)));
            #print(current);
            openSet.remove(current);
            validNeighbors = [neigh for neigh in self.getNeighborsList(current) if ((neigh in self.map.keys()) and (self.map[neigh] is not 1))];
            #print(validNeighbors);
            for neighbor in validNeighbors:
                tentative_gScore = gScore[current] + 1;
                if neighbor not in gScore.keys() or tentative_gScore < gScore[neighbor]:
                    cameFrom[neighbor] = current;
                    gScore[neighbor] = tentative_gScore;
                    fScore[neighbor] = gScore[neighbor] + self.dist(neighbor,start);
                    if neighbor not in openSet:
                        openSet.add(neighbor);
        items = gScore.keys();
        longest = max(items,key=(lambda item : gScore[item]));
        return gScore[longest];
                

    def dist(self,p1,p2):
        return (abs(p1[0]-p2[0])+abs(p1[1]-p2[1]));
        
                

    def getOffset(self,pos,direction):
        if (direction == 1):
            return [pos[0],pos[1]-1];
        elif (direction == 2):
            return [pos[0],pos[1]+1];
        elif (direction == 3):
            return [pos[0]-1,pos[1]];
        elif (direction == 4):
            return [pos[0]+1,pos[1]];
        return pos;

    def getOffsetTuple(self,pos,direction):
        pos2 = self.getOffset(pos,direction);
        return (pos2[0],pos2[1]);

    def getNeighborsList(self,pos):
        result = [];
        for i in range(4):
            result.append(self.getOffsetTuple(pos,i+1));
        return result;

    def getNeighborsValues(self,pos):
        result = [];
        for i in range(4):
            if (self.getOffsetTuple(pos,i+1) in self.map.keys()):
                result.append(self.map[self.getOffsetTuple(pos,i+1)]);
            else:
                result.append(None);
        return result;
            
            
            

    def output(self,output):
        self.lastPos = self.pos.copy();
        if (output==0):
            self.map[self.getOffsetTuple(self.pos,self.lastInput)] = 1;
            print(self.pos);
            self.show_map(self.getOffsetTuple(self.pos,self.lastInput));
        elif output == 1:
            self.pos = self.getOffset(self.pos,self.lastInput);
            self.map[(self.pos[0],self.pos[1])] = 0;
            print(self.pos);
            self.show_map();
        elif output == 2:
            print("found!");
            
            self.pos = self.getOffset(self.pos,self.lastInput);
            self.map[(self.pos[0],self.pos[1])] = 2;
            self.show_map();
            self.oxygenLocation = self.pos;
            #print(f"best path: {self.pathTo((0,0),self.pos)}");
            #print(f"shortest path: {len(self.pathTo((0,0),self.pos))}");
            #while(True):
                #x = 4;
            
    def show_map(self,specificUpdate=None):
        self.update_screen((self.lastPos[0],self.lastPos[1]));


        if (specificUpdate is not None):
            self.update_screen(specificUpdate)



        if self.navTarget is not None:
            self.update_screen(tuple(self.navTarget),color=(0,100,150));

        if self.prevNav is not None and self.prevNav != self.navTarget:
            for p in self.map.keys():
                self.update_screen(p);
            

        self.prevNav = self.navTarget;
        for p in self.pointPath:
            self.update_screen(p,color=[0.5,(255,255,0)]);

        box = pygame.Rect((self.pos[0]+30)*self.scale,(self.pos[1]+30)*self.scale,self.scale,self.scale);
        pygame.draw.rect(self.background,(255,0,0),box);
        self.screen.blit(self.background, (0, 0));
        pygame.display.flip()
        pygame.event.pump();
        
        
        

    def update_screen(self,point,x=None,y=None,color=None):
        #print(self.map);
        if (x == None):
            x = point[0];
        if (y == None):
            y = point[1];
        tempColor = None;
        if type(color) is list:
            tempColor = color;
            color = None;
        if (color is None):
            colorId = 3;
            if (point in self.map.keys()):
                colorId = self.map[point];
            colors = [(0,0,0),(255,255,255),(0,0,255),(100,100,100)]
            color = colors[colorId]
            if self.navTarget is not None and point[0] == self.navTarget[0] and point[1] == self.navTarget[1]:
                color = (0,100,150);
        if (tempColor is not None):
            color = (color[0]*(1-tempColor[0])+tempColor[1][0]*tempColor[0],color[1]*(1-tempColor[0])+tempColor[1][1]*tempColor[0],color[2]*(1-tempColor[0])+tempColor[1][2]*tempColor[0]);
            
        box = pygame.Rect((x+30)*self.scale,(y+30)*self.scale,self.scale,self.scale);


        pygame.draw.rect(self.background,color,box);

#problem 16

class Problem16:

    def phasePattern(self,position,length):
        base = [0,1,0,-1];
        repeat = 0;
        cycle = 0;
        result = [];
        while len(result) <= length:
            result.append(base[cycle]);
            repeat += 1;
            if repeat >= position+1:
                repeat = 0;
                cycle = (cycle + 1)%4;
        #print(f"Pattern: {result}");
        return result[1:];

    def doPhase(self,prevList):
        result = [];
        for i in range(len(prevList)):
            pattern = self.phasePattern(i,len(prevList));
            acc = 0;
            for (el,pat) in zip(prevList,pattern):
                acc += el*pat%10;
                acc %= 10;
            result.append(acc);
            
        return result;

    def getPhases(self,inList,phases):
        result = inList.copy();
        for i in range(phases):
            print(i);
            result = self.doPhase(result);
        return result;

    def splitSignal(self,signal,repeat=1):
        string = str(signal);
        result1 = [int(el) for el in string];
        output = [];
        for i in range(repeat):
            output += result1;
        return output;
        

    @staticmethod
    def main():
        
        
        p = Problem16();
        inputNum = 59791875142707344554745984624833270124746225787022156176259864082972613206097260696475359886661459314067969858521185244807128606896674972341093111690401527976891268108040443281821862422244152800144859031661510297789792278726877676645835805097902853584093615895099152578276185267316851163313487136731134073054989870018294373731775466754420075119913101001966739563592696702233028356328979384389178001923889641041703308599918672055860556825287836987992883550004999016194930620165247185883506733712391462975446192414198344745434022955974228926237100271949068464343172968939069550036969073411905889066207300644632441054836725463178144030305115977951503567;
        inputSignal = p.splitSignal(inputNum,repeat=1000);
        print(p.getPhases(inputSignal,100)[5979187:5979187+8]);
            
        
#problem17
        
class ScaffoldInterface(IntcodeInterface):

    def __init__(self):
        self.screen = [];
        self.squareScreen = [];

    def output(self,output):
        if (output) == 35:
            self.screen.append('#');
        elif (output) == 46:
            self.screen.append('.');
        elif (output) == 10:
            self.screen.append('\n');
        elif (output) == 86:
            self.screen.append('V');
        elif (output) == 62:
            self.screen.append('>');
        elif (output) == 60:
            self.screen.append('<');
        elif (output) == 94:
            self.screen.append('^');
        elif (output) == 88:
            self.screen.append('X');
        else:
            print(f'error: unrecognized ascii num {output}');

    def input(self):
        return 0;

    def mapScaffolding(self):
        j = 0;
        self.scaffolding = [[]]
        self.squareScreen = [[]];
        for char in self.screen:
            #print(self.scaffolding);
            if char == '\n':
                j += 1;
                self.scaffolding.append([]);
                self.squareScreen.append([]);
            else:
                self.squareScreen[j].append(char);
                if char in '<>^V#':
                    self.scaffolding[j].append(1);
                elif char in 'X.':
                    self.scaffolding[j].append(0);
        print(self.scaffolding);
        while [] in self.scaffolding:
            self.scaffolding.remove([]);
        while [] in self.squareScreen:
            self.squareScreen.remove([]);

    def findIntersections(self):
        result = [];
        for i in range(len(self.scaffolding)):
            for j in range(len(self.scaffolding[i])):
                if self.scaffolding[i][j] == 1:
                    array = [i,j];
                    neighbors = self.getNeighboringScaff(array);
                    if len(neighbors) >= 3:
                        result.append([i,j]);
        return result;

    def getNeighboringScaff(self,pos):
        result = [];
        #print(len(self.scaffolding));
        #print(len(self.scaffolding[0]));
        #print(self.scaffolding[pos[0]][pos[1]]);
        #print(len(self.scaffolding[pos[0]]));
        #print(pos);
        tempPos = [pos[0],pos[1]-1];
        #print(tempPos);
        if (tempPos[1] >= 0 and tempPos[1] < len(self.scaffolding[pos[0]])):
            if self.scaffolding[tempPos[0]][tempPos[1]] == 1:
                result.append(3);
        tempPos = [pos[0],pos[1]+1];
        #print(tempPos);
        if (tempPos[1] >= 0 and tempPos[1] < len(self.scaffolding[pos[0]])):
            if self.scaffolding[tempPos[0]][tempPos[1]] == 1:
                result.append(1);
        tempPos = [pos[0]-1,pos[1]];
        #print(tempPos);
        if (tempPos[0] >= 0 and tempPos[0] < len(self.scaffolding)):
            if self.scaffolding[tempPos[0]][tempPos[1]] == 1:
                result.append(0);
        tempPos = [pos[0]+1,pos[1]];
        #print(tempPos);
        #print(self.scaffolding[tempPos[0]]);
        if (tempPos[0] >= 0 and tempPos[0] < len(self.scaffolding)):
            if self.scaffolding[tempPos[0]][tempPos[1]] == 1:
                result.append(2);
        return result;

    def getRobotPos(self):
        for i in range(len(self.squareScreen)):
            for j in range(len(self.squareScreen[i])):
                if str(self.squareScreen[i][j]) in 'X<>^V':
                    return [i,j];

    def incrementDirection(self,start,direction):
        end = start+direction;
        if end >= 4:
            return end-4;
        if end <= -1:
            return end+4;
        return end;

    def directionBetween(self,dir1,dir2):
        if dir1 == dir2:
            return 0;
        if (dir2 == self.incrementDirection(dir1,-1)):
            return -1;
        if (dir2 == self.incrementDirection(dir1,1)):
            return 1;
        return -1;
        
    def getOffset(self,pos,direction):
        if (direction == 0):
            return [pos[0]-1,pos[1]];
        elif (direction == 1):
            return [pos[0],pos[1]+1];
        elif (direction == 2):
            return [pos[0]+1,pos[1]];
        elif (direction == 3):
            return [pos[0],pos[1]-1];
        return pos;


    def findScaffoldPath(self):
        result = [];
        currentPos = self.getRobotPos();
        direction = '^>V<'.index(self.squareScreen[currentPos[0]][currentPos[1]]);
        targetDir = self.getNeighboringScaff(currentPos)[0];
        print(targetDir);
        directions = {-1:'L',1:'R',0:0};
        
        while direction != targetDir:
            print(direction);
            turnDir = self.directionBetween(direction,targetDir);
            print(turnDir);
            result.append(directions[turnDir]);
            direction = self.incrementDirection(direction,turnDir);
        
        while True:
            neighbors = self.getNeighboringScaff(currentPos);
            if direction in neighbors:
                result.append('F');
                #print('f');
                currentPos = self.getOffset(currentPos,direction);
            elif self.incrementDirection(direction,1) in neighbors:
                result.append(directions[1]);
                #print(directions[1]);
                direction = self.incrementDirection(direction,1);
            elif self.incrementDirection(direction,-1) in neighbors:
                result.append(directions[-1]);
                #print(directions[-1]);
                direction = self.incrementDirection(direction,-1);
            else:
                return result;

    def encodeScaffoldPath(self,path):
        codedPath = [];
        currentForward = 0;
        for p in path:
            if p == 'F':
                currentForward += 1;
            else:
                if currentForward != 0:
                    codedPath.append(currentForward)
                    currentForward = 0;
                codedPath.append(p);
        return(codedPath);
        #for i in range(1,11):
         #   for j in range(1,11):
         #       for k in range(1,11):
          #          functions = self.getValidatedMovementFunctions(codedPath,i,j,k);
           #         if functions is not None:
            #            return [self.getMainRoutine(codedPath,functions)] + functions;
    
    def getValidatedMovementFunctions(self,codedPath,*funcLengths):
        emptiedPath = codedPath.copy();
        funcs = [];
        for i in funcLengths:
            funcs.append(emptiedPath[:i]);
#            emptiedPath.remove


    def get_all_in(self, one, another):
        for element in one:
            if element in another:
                yield element
                
    def sublist(self, ls1, ls2):
        for x1, x2 in zip(get_all_in(ls1, ls2), get_all_in(ls2, ls1)):
            if x1 != x2:
                return False

        return True
    

                
                
    
class Problem17:

    def findChecksumThing(self):
        scaff = ScaffoldInterface();
        computer = IntcodeComputer();
        code = [1,330,331,332,109,3170,1102,1182,1,16,1101,0,1469,24,102,1,0,570,1006,570,36,1002,571,1,0,1001,570,-1,570,1001,24,1,24,1106,0,18,1008,571,0,571,1001,16,1,16,1008,16,1469,570,1006,570,14,21102,1,58,0,1105,1,786,1006,332,62,99,21102,1,333,1,21101,0,73,0,1105,1,579,1101,0,0,572,1102,1,0,573,3,574,101,1,573,573,1007,574,65,570,1005,570,151,107,67,574,570,1005,570,151,1001,574,-64,574,1002,574,-1,574,1001,572,1,572,1007,572,11,570,1006,570,165,101,1182,572,127,1002,574,1,0,3,574,101,1,573,573,1008,574,10,570,1005,570,189,1008,574,44,570,1006,570,158,1106,0,81,21101,340,0,1,1106,0,177,21101,0,477,1,1106,0,177,21102,1,514,1,21102,1,176,0,1106,0,579,99,21101,0,184,0,1106,0,579,4,574,104,10,99,1007,573,22,570,1006,570,165,101,0,572,1182,21102,1,375,1,21101,0,211,0,1106,0,579,21101,1182,11,1,21102,1,222,0,1106,0,979,21102,1,388,1,21101,233,0,0,1105,1,579,21101,1182,22,1,21101,244,0,0,1105,1,979,21101,0,401,1,21102,1,255,0,1106,0,579,21101,1182,33,1,21101,0,266,0,1106,0,979,21102,414,1,1,21101,277,0,0,1106,0,579,3,575,1008,575,89,570,1008,575,121,575,1,575,570,575,3,574,1008,574,10,570,1006,570,291,104,10,21101,1182,0,1,21101,0,313,0,1105,1,622,1005,575,327,1102,1,1,575,21101,0,327,0,1105,1,786,4,438,99,0,1,1,6,77,97,105,110,58,10,33,10,69,120,112,101,99,116,101,100,32,102,117,110,99,116,105,111,110,32,110,97,109,101,32,98,117,116,32,103,111,116,58,32,0,12,70,117,110,99,116,105,111,110,32,65,58,10,12,70,117,110,99,116,105,111,110,32,66,58,10,12,70,117,110,99,116,105,111,110,32,67,58,10,23,67,111,110,116,105,110,117,111,117,115,32,118,105,100,101,111,32,102,101,101,100,63,10,0,37,10,69,120,112,101,99,116,101,100,32,82,44,32,76,44,32,111,114,32,100,105,115,116,97,110,99,101,32,98,117,116,32,103,111,116,58,32,36,10,69,120,112,101,99,116,101,100,32,99,111,109,109,97,32,111,114,32,110,101,119,108,105,110,101,32,98,117,116,32,103,111,116,58,32,43,10,68,101,102,105,110,105,116,105,111,110,115,32,109,97,121,32,98,101,32,97,116,32,109,111,115,116,32,50,48,32,99,104,97,114,97,99,116,101,114,115,33,10,94,62,118,60,0,1,0,-1,-1,0,1,0,0,0,0,0,0,1,8,22,0,109,4,1202,-3,1,587,20102,1,0,-1,22101,1,-3,-3,21101,0,0,-2,2208,-2,-1,570,1005,570,617,2201,-3,-2,609,4,0,21201,-2,1,-2,1105,1,597,109,-4,2106,0,0,109,5,1202,-4,1,630,20102,1,0,-2,22101,1,-4,-4,21101,0,0,-3,2208,-3,-2,570,1005,570,781,2201,-4,-3,653,20101,0,0,-1,1208,-1,-4,570,1005,570,709,1208,-1,-5,570,1005,570,734,1207,-1,0,570,1005,570,759,1206,-1,774,1001,578,562,684,1,0,576,576,1001,578,566,692,1,0,577,577,21101,0,702,0,1106,0,786,21201,-1,-1,-1,1105,1,676,1001,578,1,578,1008,578,4,570,1006,570,724,1001,578,-4,578,21102,1,731,0,1106,0,786,1106,0,774,1001,578,-1,578,1008,578,-1,570,1006,570,749,1001,578,4,578,21102,756,1,0,1106,0,786,1106,0,774,21202,-1,-11,1,22101,1182,1,1,21102,1,774,0,1106,0,622,21201,-3,1,-3,1105,1,640,109,-5,2106,0,0,109,7,1005,575,802,21001,576,0,-6,20101,0,577,-5,1106,0,814,21102,1,0,-1,21102,1,0,-5,21101,0,0,-6,20208,-6,576,-2,208,-5,577,570,22002,570,-2,-2,21202,-5,63,-3,22201,-6,-3,-3,22101,1469,-3,-3,1202,-3,1,843,1005,0,863,21202,-2,42,-4,22101,46,-4,-4,1206,-2,924,21101,0,1,-1,1105,1,924,1205,-2,873,21102,35,1,-4,1105,1,924,2102,1,-3,878,1008,0,1,570,1006,570,916,1001,374,1,374,2101,0,-3,895,1102,2,1,0,1202,-3,1,902,1001,438,0,438,2202,-6,-5,570,1,570,374,570,1,570,438,438,1001,578,558,921,21002,0,1,-4,1006,575,959,204,-4,22101,1,-6,-6,1208,-6,63,570,1006,570,814,104,10,22101,1,-5,-5,1208,-5,27,570,1006,570,810,104,10,1206,-1,974,99,1206,-1,974,1101,0,1,575,21101,0,973,0,1106,0,786,99,109,-7,2106,0,0,109,6,21101,0,0,-4,21101,0,0,-3,203,-2,22101,1,-3,-3,21208,-2,82,-1,1205,-1,1030,21208,-2,76,-1,1205,-1,1037,21207,-2,48,-1,1205,-1,1124,22107,57,-2,-1,1205,-1,1124,21201,-2,-48,-2,1106,0,1041,21101,-4,0,-2,1106,0,1041,21101,-5,0,-2,21201,-4,1,-4,21207,-4,11,-1,1206,-1,1138,2201,-5,-4,1059,2102,1,-2,0,203,-2,22101,1,-3,-3,21207,-2,48,-1,1205,-1,1107,22107,57,-2,-1,1205,-1,1107,21201,-2,-48,-2,2201,-5,-4,1090,20102,10,0,-1,22201,-2,-1,-2,2201,-5,-4,1103,2101,0,-2,0,1105,1,1060,21208,-2,10,-1,1205,-1,1162,21208,-2,44,-1,1206,-1,1131,1106,0,989,21102,1,439,1,1106,0,1150,21101,0,477,1,1106,0,1150,21102,1,514,1,21101,1149,0,0,1106,0,579,99,21102,1,1157,0,1105,1,579,204,-2,104,10,99,21207,-3,22,-1,1206,-1,1138,1201,-5,0,1176,1202,-4,1,0,109,-6,2106,0,0,12,13,50,1,11,1,50,1,1,13,48,1,1,1,9,1,1,1,48,1,1,1,7,7,46,1,1,1,9,1,1,1,1,1,46,1,1,1,9,1,1,1,1,1,23,11,12,1,1,1,9,1,1,1,1,1,23,1,9,1,2,11,1,1,9,1,1,1,1,1,23,1,9,1,2,1,11,1,9,1,1,1,1,1,23,1,9,14,1,1,9,1,1,1,1,1,23,1,9,2,1,1,9,1,1,1,9,1,1,1,1,1,23,1,9,2,1,1,9,1,1,11,1,11,5,11,9,2,1,1,9,1,15,1,7,1,5,1,19,2,1,1,9,1,15,11,1,11,11,2,1,1,9,1,23,1,1,1,1,1,1,1,7,1,11,2,1,1,9,1,23,1,1,1,1,1,1,1,7,1,11,2,1,1,9,1,23,1,1,1,1,1,1,1,7,1,11,2,1,1,9,1,23,1,1,1,1,1,1,1,7,1,1,12,1,1,9,1,23,1,1,1,1,1,1,1,7,1,1,1,10,1,1,11,23,1,1,1,1,1,1,1,7,1,1,1,10,1,35,1,1,1,1,1,1,1,7,1,1,1,10,9,27,7,7,1,1,1,48,1,1,1,9,1,1,1,48,13,1,1,50,1,11,1,50,13,10];
    
        computer.run_intcode(code,scaff);

        print(''.join(scaff.screen));
        scaff.mapScaffolding();
        intersections = scaff.findIntersections();
        result = sum([scaff[0]*scaff[1] for scaff in intersections]);
        print(result);
        path=scaff.findScaffoldPath();
        path = (scaff.encodeScaffoldPath(path));
        print(path);
        path2 = [];
        polarity = 1;
        tempList = [];
        for i in path:
            polarity = (polarity + 1)%2
            tempList.append(i);
            if (polarity == 1):
                path2.append(tempList);
                tempList = [];
        path3 = ([''.join([str(thing) for thing in sub]) for sub in path2]);
        print(path3);
        
        a = (path[:14]);
        b = (path[28:46]);
        c = (path[-5:-1])
        print(a);
        print(b);
        print(c);
        print(a+a+b+a+c);
        print(path);
        print(a+a+b+a+c == path);

        inputs = self.encodeAscii('aabac') + self.encodeAscii(a) + self.encodeAscii(b) + self.encodeAscii(c) + [110];
        print(inputs);
        int2 = IntcodeBufferInterface(inputs);
        code2 = [2,330,331,332,109,3170,1102,1182,1,16,1101,0,1469,24,102,1,0,570,1006,570,36,1002,571,1,0,1001,570,-1,570,1001,24,1,24,1106,0,18,1008,571,0,571,1001,16,1,16,1008,16,1469,570,1006,570,14,21102,1,58,0,1105,1,786,1006,332,62,99,21102,1,333,1,21101,0,73,0,1105,1,579,1101,0,0,572,1102,1,0,573,3,574,101,1,573,573,1007,574,65,570,1005,570,151,107,67,574,570,1005,570,151,1001,574,-64,574,1002,574,-1,574,1001,572,1,572,1007,572,11,570,1006,570,165,101,1182,572,127,1002,574,1,0,3,574,101,1,573,573,1008,574,10,570,1005,570,189,1008,574,44,570,1006,570,158,1106,0,81,21101,340,0,1,1106,0,177,21101,0,477,1,1106,0,177,21102,1,514,1,21102,1,176,0,1106,0,579,99,21101,0,184,0,1106,0,579,4,574,104,10,99,1007,573,22,570,1006,570,165,101,0,572,1182,21102,1,375,1,21101,0,211,0,1106,0,579,21101,1182,11,1,21102,1,222,0,1106,0,979,21102,1,388,1,21101,233,0,0,1105,1,579,21101,1182,22,1,21101,244,0,0,1105,1,979,21101,0,401,1,21102,1,255,0,1106,0,579,21101,1182,33,1,21101,0,266,0,1106,0,979,21102,414,1,1,21101,277,0,0,1106,0,579,3,575,1008,575,89,570,1008,575,121,575,1,575,570,575,3,574,1008,574,10,570,1006,570,291,104,10,21101,1182,0,1,21101,0,313,0,1105,1,622,1005,575,327,1102,1,1,575,21101,0,327,0,1105,1,786,4,438,99,0,1,1,6,77,97,105,110,58,10,33,10,69,120,112,101,99,116,101,100,32,102,117,110,99,116,105,111,110,32,110,97,109,101,32,98,117,116,32,103,111,116,58,32,0,12,70,117,110,99,116,105,111,110,32,65,58,10,12,70,117,110,99,116,105,111,110,32,66,58,10,12,70,117,110,99,116,105,111,110,32,67,58,10,23,67,111,110,116,105,110,117,111,117,115,32,118,105,100,101,111,32,102,101,101,100,63,10,0,37,10,69,120,112,101,99,116,101,100,32,82,44,32,76,44,32,111,114,32,100,105,115,116,97,110,99,101,32,98,117,116,32,103,111,116,58,32,36,10,69,120,112,101,99,116,101,100,32,99,111,109,109,97,32,111,114,32,110,101,119,108,105,110,101,32,98,117,116,32,103,111,116,58,32,43,10,68,101,102,105,110,105,116,105,111,110,115,32,109,97,121,32,98,101,32,97,116,32,109,111,115,116,32,50,48,32,99,104,97,114,97,99,116,101,114,115,33,10,94,62,118,60,0,1,0,-1,-1,0,1,0,0,0,0,0,0,1,8,22,0,109,4,1202,-3,1,587,20102,1,0,-1,22101,1,-3,-3,21101,0,0,-2,2208,-2,-1,570,1005,570,617,2201,-3,-2,609,4,0,21201,-2,1,-2,1105,1,597,109,-4,2106,0,0,109,5,1202,-4,1,630,20102,1,0,-2,22101,1,-4,-4,21101,0,0,-3,2208,-3,-2,570,1005,570,781,2201,-4,-3,653,20101,0,0,-1,1208,-1,-4,570,1005,570,709,1208,-1,-5,570,1005,570,734,1207,-1,0,570,1005,570,759,1206,-1,774,1001,578,562,684,1,0,576,576,1001,578,566,692,1,0,577,577,21101,0,702,0,1106,0,786,21201,-1,-1,-1,1105,1,676,1001,578,1,578,1008,578,4,570,1006,570,724,1001,578,-4,578,21102,1,731,0,1106,0,786,1106,0,774,1001,578,-1,578,1008,578,-1,570,1006,570,749,1001,578,4,578,21102,756,1,0,1106,0,786,1106,0,774,21202,-1,-11,1,22101,1182,1,1,21102,1,774,0,1106,0,622,21201,-3,1,-3,1105,1,640,109,-5,2106,0,0,109,7,1005,575,802,21001,576,0,-6,20101,0,577,-5,1106,0,814,21102,1,0,-1,21102,1,0,-5,21101,0,0,-6,20208,-6,576,-2,208,-5,577,570,22002,570,-2,-2,21202,-5,63,-3,22201,-6,-3,-3,22101,1469,-3,-3,1202,-3,1,843,1005,0,863,21202,-2,42,-4,22101,46,-4,-4,1206,-2,924,21101,0,1,-1,1105,1,924,1205,-2,873,21102,35,1,-4,1105,1,924,2102,1,-3,878,1008,0,1,570,1006,570,916,1001,374,1,374,2101,0,-3,895,1102,2,1,0,1202,-3,1,902,1001,438,0,438,2202,-6,-5,570,1,570,374,570,1,570,438,438,1001,578,558,921,21002,0,1,-4,1006,575,959,204,-4,22101,1,-6,-6,1208,-6,63,570,1006,570,814,104,10,22101,1,-5,-5,1208,-5,27,570,1006,570,810,104,10,1206,-1,974,99,1206,-1,974,1101,0,1,575,21101,0,973,0,1106,0,786,99,109,-7,2106,0,0,109,6,21101,0,0,-4,21101,0,0,-3,203,-2,22101,1,-3,-3,21208,-2,82,-1,1205,-1,1030,21208,-2,76,-1,1205,-1,1037,21207,-2,48,-1,1205,-1,1124,22107,57,-2,-1,1205,-1,1124,21201,-2,-48,-2,1106,0,1041,21101,-4,0,-2,1106,0,1041,21101,-5,0,-2,21201,-4,1,-4,21207,-4,11,-1,1206,-1,1138,2201,-5,-4,1059,2102,1,-2,0,203,-2,22101,1,-3,-3,21207,-2,48,-1,1205,-1,1107,22107,57,-2,-1,1205,-1,1107,21201,-2,-48,-2,2201,-5,-4,1090,20102,10,0,-1,22201,-2,-1,-2,2201,-5,-4,1103,2101,0,-2,0,1105,1,1060,21208,-2,10,-1,1205,-1,1162,21208,-2,44,-1,1206,-1,1131,1106,0,989,21102,1,439,1,1106,0,1150,21101,0,477,1,1106,0,1150,21102,1,514,1,21101,1149,0,0,1106,0,579,99,21102,1,1157,0,1105,1,579,204,-2,104,10,99,21207,-3,22,-1,1206,-1,1138,1201,-5,0,1176,1202,-4,1,0,109,-6,2106,0,0,12,13,50,1,11,1,50,1,1,13,48,1,1,1,9,1,1,1,48,1,1,1,7,7,46,1,1,1,9,1,1,1,1,1,46,1,1,1,9,1,1,1,1,1,23,11,12,1,1,1,9,1,1,1,1,1,23,1,9,1,2,11,1,1,9,1,1,1,1,1,23,1,9,1,2,1,11,1,9,1,1,1,1,1,23,1,9,14,1,1,9,1,1,1,1,1,23,1,9,2,1,1,9,1,1,1,9,1,1,1,1,1,23,1,9,2,1,1,9,1,1,11,1,11,5,11,9,2,1,1,9,1,15,1,7,1,5,1,19,2,1,1,9,1,15,11,1,11,11,2,1,1,9,1,23,1,1,1,1,1,1,1,7,1,11,2,1,1,9,1,23,1,1,1,1,1,1,1,7,1,11,2,1,1,9,1,23,1,1,1,1,1,1,1,7,1,11,2,1,1,9,1,23,1,1,1,1,1,1,1,7,1,1,12,1,1,9,1,23,1,1,1,1,1,1,1,7,1,1,1,10,1,1,11,23,1,1,1,1,1,1,1,7,1,1,1,10,1,35,1,1,1,1,1,1,1,7,1,1,1,10,9,27,7,7,1,1,1,48,1,1,1,9,1,1,1,48,13,1,1,50,1,11,1,50,13,10];
        computer = IntcodeComputer();
        computer.run_intcode(code2,int2);
        print(int2.outputs);

    def encodeAscii(self,asc):
        toConvert = ','.join([str(item) for item in asc]) + '\n';
        chars = {',':44,'a':65,'b':66,'c':67,'R':82,'L':76,'\n':10,'0':48,'1':49,'2':50,'3':51,'4':52,'5':53,'6':54,'7':55,'8':56,'9':57};
        return [chars[i] for i in toConvert];            
        
        
        
        
    
#problem    
class TractorCodeInterface(IntcodeInterface):
    def __init__(self,dims,startPoint=[0,0]):
        self.dims = dims;
        self.testingPos = [1,0];
        self.array = [[0 for i in range(self.dims[0]+1)] for j in range(self.dims[1]+1)];
        self.inputPolarity = 0;
        self.allTested = False;
        
    def output(self,output):
        self.array[self.testingPos[0]][self.testingPos[1]] = output;
        self.incrementPos();
        self.inputPolarity = 0;

    def input(self):
        out = self.testingPos[self.inputPolarity];
        self.inputPolarity += 1;
        return out;

    def incrementPos(self):
        self.testingPos[0] += 1;
        if self.testingPos[0] > self.dims[0]:
            self.testingPos[1] += 1;
            self.testingPos[0] = 0;
        if (self.testingPos[1] > self.dims[1]):
            self.allTested = True;

class Problem19:

    def __init__(self):
        self.computer = IntcodeComputer();
        self.testCode = [109,424,203,1,21101,11,0,0,1105,1,282,21102,18,1,0,1105,1,259,1201,1,0,221,203,1,21102,1,31,0,1105,1,282,21101,38,0,0,1105,1,259,20102,1,23,2,21202,1,1,3,21102,1,1,1,21101,0,57,0,1106,0,303,1201,1,0,222,21001,221,0,3,21002,221,1,2,21101,0,259,1,21102,80,1,0,1106,0,225,21102,1,93,2,21101,0,91,0,1105,1,303,2102,1,1,223,21002,222,1,4,21101,0,259,3,21102,225,1,2,21101,0,225,1,21102,1,118,0,1105,1,225,21001,222,0,3,21101,0,73,2,21101,133,0,0,1105,1,303,21202,1,-1,1,22001,223,1,1,21101,148,0,0,1106,0,259,2102,1,1,223,20101,0,221,4,21001,222,0,3,21102,1,11,2,1001,132,-2,224,1002,224,2,224,1001,224,3,224,1002,132,-1,132,1,224,132,224,21001,224,1,1,21102,195,1,0,105,1,109,20207,1,223,2,21002,23,1,1,21101,-1,0,3,21101,214,0,0,1105,1,303,22101,1,1,1,204,1,99,0,0,0,0,109,5,2101,0,-4,249,22101,0,-3,1,22101,0,-2,2,21201,-1,0,3,21101,250,0,0,1106,0,225,22101,0,1,-4,109,-5,2106,0,0,109,3,22107,0,-2,-1,21202,-1,2,-1,21201,-1,-1,-1,22202,-1,-2,-2,109,-3,2105,1,0,109,3,21207,-2,0,-1,1206,-1,294,104,0,99,22101,0,-2,-2,109,-3,2105,1,0,109,5,22207,-3,-4,-1,1206,-1,346,22201,-4,-3,-4,21202,-3,-1,-1,22201,-4,-1,2,21202,2,-1,-1,22201,-4,-1,1,21202,-2,1,3,21102,1,343,0,1106,0,303,1106,0,415,22207,-2,-3,-1,1206,-1,387,22201,-3,-2,-3,21202,-2,-1,-1,22201,-3,-1,3,21202,3,-1,-1,22201,-3,-1,2,22101,0,-4,1,21102,1,384,0,1105,1,303,1105,1,415,21202,-4,-1,-4,22201,-4,-3,-4,22202,-3,-2,-2,22202,-2,-4,-4,22202,-3,-2,-3,21202,-4,-1,-2,22201,-3,-2,1,21202,1,1,-4,109,-5,2105,1,0];
        self.map = {};
        self.rowIndices = {};
        self.beamedRows = -1;
        self.buffer = IntcodeBufferInterface([]);
        self.lastRowStart = 0;

    def findSquare(self,dims,start=[0,0]):
        result = [];
        chars = ['.','#'];
        for i in range(start[0],dims[0]+1+start[0]):
            result.append([]);
            for j in range(start[1],dims[1]+1+start[1]):
                result.append(chars[self.testPoint([i,j])]);
        return result;

    def testPoint(self,pos):
        self.buffer.inputs = pos;
        self.computer.run_intcode(self.testCode.copy(),interface=self.buffer);
        out = self.buffer.outputs.pop();
        return out;

    def fillBeamRow(self,row):
        print(f"Beaming row: {row}");
        if row == self.beamedRows+1:
            currentX = self.lastRowStart;
            beamOutput = -1;
            while beamOutput != 1:
                #print(f"beaming col {currentX}")
                #print(beamOutput);
                beamOutput = self.testPoint([currentX,row]);
                self.map[(currentX,row)] = beamOutput;
                currentX += 1;
            self.lastRowStart = currentX-1;
            while beamOutput != 0:
                #print(f"beaming col {currentX}")
                beamOutput = self.testPoint([currentX,row]);
                #print(beamOutput);
                self.map[(currentX,row)] = beamOutput;
                currentX += 1;
            self.rowIndices[row] = [self.lastRowStart,currentX-1];
            self.beamedRows += 1;
        elif row <= self.beamedRows:
            return;
        else:
            raise ValueError(f"Attempted to determine beam of row {row} before row {row-1}");

    def getRowWidth(self,row):
        return self.rowIndices[row][1]-self.rowIndices[row][0];

    def findBeamSquare(self,size):
        #hardcoded start b/c rows 1-4 don't have a beam
        self.rowIndices = {1:[0,0],2:[0,0],3:[0,0],4:[0,0],5:[0,0]};
        self.fillBeamRow(0);
        self.beamedRows = 5;
        while(True):
            
            if (self.beamedRows < size or self.getRowWidth(self.beamedRows) < size):
                self.fillBeamRow(self.beamedRows + 1);
            else:
                topRow = self.beamedRows - size+1;
                sharedIndices = len(set(range(self.rowIndices[self.beamedRows][0],self.rowIndices[self.beamedRows][1])).union(set(range(self.rowIndices[topRow][0],self.rowIndices[topRow][1]))));
                print(sharedIndices);
                if (sharedIndices < size):
                    self.fillBeamRow(self.beamedRows + 1);
                else:
                    return [self.rowIndices[self.beamedRows][0],topRow];
                
                    
                        
                    
                

        
    
        
def t3WideNum(num):
    result = str(num)
    space = 3-len(result);
    if space > 0:
        space -= 1;
        result = result + ' ';
    if space > 0:
        result = ' ' + result;
    return result;

if __name__ == "__main__":
    
    Problem16.main();
    
    

    
    
    
