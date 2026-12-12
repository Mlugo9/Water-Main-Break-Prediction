# Water-Main-Break-Prediction
Python-based predictive maintenance system for NYC water main breaks using historical data and machine learning.

## Part 1 Requirements



## Part 2 Requirements
Beyond the object-oriented pipeline, our system incorporates the requirements for the project to keep data processing fast, readable, and memory-efficient:

1. **List Comprehension (`predictor.py` — `Broken.make_curves`)**
   * We use a list comprehension (`[info["risk"] for info in self.results.values()]`) to pull the calculated risk scores out of our results dictionary and build the data needed for the 15-year risk curves.

2. **Built-in Library (`data_handler.py` — `datetime`)**
   * We use Python's built-in `datetime` module (`datetime.strptime`) to convert the raw date strings from the CSV's `"Created Date"` column into actual datetime objects so we can filter by year and calculate the time span between breaks.

3. **Generator Function (`data_handler.py` — `stream_break_records`)**
   * `stream_break_records(df)` uses `yield` to read through the DataFrame and pass one formatted break record dictionary at a time instead of creating a whole extra list in memory.

4. **Special Functions (`data_handler.py` & `predictor.py` — `filter`, `lambda`, `zip`)**
   * In `data_handler.py`, we use `filter()` with a `lambda` function inside `filter_records()` to keep only valid break records from 2020 onward. In `predictor.py`, we use `zip()` inside `predict_all()` to pair each `Pipe` object with its calculated break probability.

## Instructions
  
