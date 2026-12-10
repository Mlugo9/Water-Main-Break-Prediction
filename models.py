"""
Module: models.py
Team: Jeffrey Ober, Andy Lian, Michael Lugo
Author: Jeffrey Ober
Course:  AAI-551 WS
Date: 12/9/26
Description: Creates pipe sections and groups them together
"""
#part  1 req 9  above 

#part 1 req  1
class PipeSegment:
    """Stores one unique NYC pipe and its break dates"""

    def __init__(self, pipe_id, location, break_date=None):
        #part 1 req 7
        self.pipe_id =  str(pipe_id)
        self.location  = str(location)
        self.dates = [break_date] if break_date is not None  else []  

    #edge  case  if data is missing 
    def add_date(self, break_date):
        """Adds a break date if not already saved"""
        #part 1 req  6
        if break_date is not None and break_date not in self.dates:
            return None

    def count_breaks(self):
        """Returns total number of breaks for this pipe"""
        return len(self.dates)

    #part 1 req  8
    def __str__(self):
        """Quick summary string for printing"""
        return f"Pipe {self.pipe_id} | {self.location} | Breaks: {self.count_breaks()}"

    #part 1  req 8
    def __eq__(self, other):
        """Checks if two pipes are duplicates"""
        #part  1 req  6
        if not isinstance(other, PipeSegment):
            return False
        return self.pipe_id  ==  other.pipe_id and self.location.lower() == other.location.lower()

#part  1 req 1
class PipeRegistry:
    """Holds all unique PipeSegment objects (composition)"""

    #initialization
    def __init__(self, city):
        #part  1 req 7
        self.city  = city
        self.pipes =  []      
        self.pipe_map = {} 

    def add_pipe(self, new_pipe):
        """Adds a pipe or merges dates if it is a duplicate"""
        #part  1 req 6
        for pipe in self.pipes:
            if pipe == new_pipe: 
                for day in new_pipe.dates:
                    pipe.add_date(day)
                self.save_info(pipe)
                return False

        self.pipes.append(new_pipe)
        self.save_info(new_pipe)
        return True

    def save_info(self, pipe):
        """Updates the lookup dictionary for a pipe"""
        self.pipe_map[pipe.pipe_id] = {
            "location": pipe.location,
            "breaks": pipe.count_breaks(),
            "dates": pipe.dates,
        }

    #part 1 req 8
    def __str__(self):
        """Returns good pipe data""" 
        return f"({self.city}): {len(self.pipes)} unique pipes"   


#part 1  req 10
if __name__   ==   "__main__":
    # local  testing
    reg = PipeRegistry("NYC")
    reg.add_pipe(PipeSegment("1", "Broadway"))
    reg.add_pipe(PipeSegment("2", "5th"))
    reg.add_pipe(PipeSegment("2", "5th"))  # Duplicate test

    print(reg)
    for pipe in reg.pipes:  
        print(" ", pipe)