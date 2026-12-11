"""
Module: data_handler.py
Team: Jeffrey Ober, Andy Lian, Michael Lugo
Author: Jeffrey Ober
Course: AAI-551 WS
Date: 12/9/26
Description: Loads open source csv data locally saved
"""

#Part 2 Req 2
from datetime import datetime
# part 1 req 3
import pandas as pd


# part 1 req 2
def import_csv(filepath="cd_18_-_water_main_break_20261208.csv"):
    """Loads the dataset"""

    # part 1 req 5
    df=pd.read_csv(filepath)

    # edge case if empty dataset
    if df.empty:
        raise ValueError(f"Empty file")

    return df

def date(date_value):
    """Formats dates """
    if pd.isna(date_value):
        return  None
    #Part 1 req 4
    try:
        date=datetime.strptime(str(date_value).strip(), 
                               "%Y %b %d %I:%M:%S %p")
        return  date
    #in case dates can't be found
    except ValueError:
        return None


#part 2 req 3
def stream_break_records(df):
    """Creates a dictionary for records"""
    for idx, row in df.iterrows():
        loc = row.get("Incident Address")
        yield {
            "segment_id": str(row.get("Unique Id", 
                                      f"SEG-{idx}")),
            "location": str(loc) if pd.notna(loc) 
                                        else "Unknown",
            "break_date": date(row.get("Created Date")),
        }

def filter_records(records):
    """Filter records from 2020 onward"""
    #part 2 Req 4
    l1= list(
        filter(
            lambda rec: rec["break_date"] is not None and rec["break_date"].year >= 2020,
            records,
        )
    )
    return l1

def get_locations(records):
    """Create a list of all locations"""
    loco=[]
    for rec in records:
        if rec["location"] != "Unknown": 
            loco.append(rec["location"])
    return loco
