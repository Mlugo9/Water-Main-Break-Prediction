"""
Module: data_handler.py
Team: Jeffrey Ober, Andy Lian, Michael Lugo
Author: Jeffrey Ober
Course: AAI-551 WS
Date: 12/9/26
Description: Loads open source csv data locally saved
"""
#Part 1 Req 9

#Part 2 Req 2
from datetime import datetime
#Part 1 Req 3
import pandas as pd


#Part 1 Req 2
def import_csv(filepath="cd_18_-_water_main_break_20261208.csv"):
    """Loads the dataset"""
    #Part 1 Req 4
    try:
        #Part 1 Req 5
        df = pd.read_csv(filepath)

        # Edge case if empty dataset
        #Part 1 Req 6
        if df.empty:
            raise ValueError(f"This file contains no data.")

        return df
    except FileNotFoundError:
        print(f"'{filepath}' is not found")
        raise
    except ValueError:
        print("Data Error")
        raise


#Part 1 Req 2
def date(date_value):
    """Formats dates """
    #Part 1 Req 6
    if pd.isna(date_value):
        return None
    #Part 1 Req 4
    try:
        #Part 2 Req 2
        return datetime.strptime(str(date_value).strip(), "%Y %b %d %I:%M:%S %p")
    except ValueError:
        return None


#Part 1 Req 2
#Part 2 Req 3
def stream_break_records(df):
    """Creates a dictionary for records for ease of access"""
    #Part 1 Req 6
    for idx, row in df.iterrows():
        loc = row.get("Incident Address")
        #Part 1 Req 7
        yield {
            "segment_id": str(row.get("Unique Id", f"SEG-{idx}")),
            "location": str(loc) if pd.notna(loc) else "Unknown",
            "break_date": date(row.get("Created Date")),
        }


#Part 1 Req 2
def filter_records(records):
    """Filter records from 2020 onward"""
    #Part 1 Req 7
    #Part 2 Req 4
    return list(
        filter(
            lambda rec: rec["break_date"] is not None and rec["break_date"].year >= 2020,
            records,
        )
    )


#Part 1 Req 2
def get_locations(records):
    """Create a list of all locations"""
    #Part 2 Req 1
    return [rec["location"] for rec in records if rec["location"] != "Unknown"]

#Part 1 Req 10
if __name__ == "__main__":
    # Local testing 
    try:
        raw_df = import_csv()
        print(f"Founf {len(raw_df)} rows.")
        recent = filter_records(stream_break_records(raw_df))
        print(f"Records from 2020: {len(recent)}")
    except (FileNotFoundError, ValueError):
        print(f"Error!")