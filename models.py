#Part 1 Req 9 
"""
Module: models.py
Team: Jeffrey Ober, Andy Lian, Michael Lugo
Author: Jeffrey Ober
Course:  AAI-551 WS
Date: 12/9/26
Description: Creates pipe sections and groups them together
"""

#part 1 req  1
class Pipe:
    """Stores one unique NYC pipe and its break dates"""

    def __init__(self, pipe_id, location, break_date=None):
        #part 1 req 7
        self.pipe_id = str(pipe_id)
        self.location = str(location)
        self.dates = []
        if break_date is not None:
            self.add_date(break_date)

    #edgecase if data is missing
    def add_date(self, break_date):
        """Adds a break date if not already saved"""
        #part 1 req 6
        if break_date is not None and break_date not in self.dates:
            self.dates.append(break_date)

    def count_breaks(self):
        """Returns total number of breaks for this pipe"""
        return len(self.dates)

    #part 1 req  8
    def __str__(self):
        """Quick summary string for printing"""
        return f"Pipe {self.pipe_id} is at {self.location} w/ {self.count_breaks()} breaks"

    def __eq__(self, other):
        """Checks if two pipes are duplicates"""
        if not isinstance(other, Pipe):
            return False
        return self.pipe_id  ==  other.pipe_id and self.location.lower() == other.location.lower()

class Pipe_Network:
    """Holds all unique Pipe objects (composition)"""

    def __init__(self, city):
        self.city  = city
        self.pipes =  []      
        self.pipe_map = {} 

    def add_pipe(self, new_pipe):
        """Adds a pipe or eliminates duplciate dates """
        for pipe in self.pipes:
            if pipe==new_pipe: 
                for day in new_pipe.dates:
                    pipe.add_date(day)
                # Saves pipe only when both match in the iteration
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

    def __str__(self):
        """Returns good pipe data""" 
        print(" ")
        return f"There are {len(self.pipes)} pipes in the network "


#Part  1  req 10
if __name__   ==   "__main__":
    # local  testing
    reg = Pipe_Network("NYC")
    reg.add_pipe(Pipe("1", "Broadway"))
    reg.add_pipe(Pipe("2", "5th"))
    reg.add_pipe(Pipe("2", "5th"))  #check if duplicate works as anticipated 

    print(reg)
    for pipe in reg.pipes:  
        print(pipe)