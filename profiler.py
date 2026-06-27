import pandas
import time
import os

class Profiler():
    def __init__(self, general_name:str, *, unique_id, outdir='.'):

        os.makedirs(f"profiling/{general_name}", exist_ok=True)
        self.file = f"profiling/{general_name}/{unique_id}.csv"
        self.full_table = pandas.DataFrame()

        self.iteration = 0
        self.new_row = dict()
        self.ts = dict()
        # Structure:
        # new_row =  {"index": 1,
        #            "function1": 11.435,
        #            "function2": 0.1432,
        #            "function3": 5.2983}


    def start(self): 
        self.new_row = dict()
        self.new_row = {"iteration" : self.iteration + 1}

        self.ts["starting_t"] = time.perf_counter()
        self.last_checkpoint = self.ts["starting_t"]

        

    def checkpoint(self, checkpoint_name:str = None):
        elapsed = time.perf_counter() - self.last_checkpoint
        self.last_checkpoint = time.perf_counter()

        self.new_row[checkpoint_name] = elapsed


    def end(self, last_checkpoint_name:str=None):
        self.iteration += 1

        if "starting_t" not in self.ts: raise Exception("start not not defined.")
        total_time = time.perf_counter() - self.ts["starting_t"]
        self.new_row["total_time"] = total_time
        
        #finishing last checkpoint
        elapsed = time.perf_counter() - self.last_checkpoint
        self.new_row[last_checkpoint_name] = elapsed
        
        
        #adding collected data to the table
        self.full_table = pandas.concat([self.full_table, pandas.DataFrame([self.new_row])], ignore_index=True)
        
    

    def save(self): 

        self.full_table['iteration'] = self.full_table['iteration'].astype(int)

        if ("total_time" in self.full_table.columns) and (self.full_table.columns[1] != "total_time"):
            moving_column = self.full_table.pop("total_time")
            self.full_table.insert(1, "total_time", moving_column)


        self.full_table.to_csv(self.file, index=False)
        

