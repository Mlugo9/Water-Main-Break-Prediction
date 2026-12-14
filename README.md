## Water-Main-Break-Prediction
This project is a Python-based predictive maintenance system for water main breaks in New York City. The program analyzes historical water main break complaints and uses statistical risk modeling to estimate the probability of future failures.

The goal of this project is to identify locations that may require additional inspection or maintenance based on their historical break records.

## Project Structure
- main.ipynb - Runs the main program and displays the prediction results and graphs
- data_handler.py - Loads the dataset, filters records, and groups complaints by address
- models.py - Contains the classes used to store and organize pipe records
- predictor.py - Calculates break probabilities, risk levels, and estimated remaining years
- test_prediciton.py - Contains the test cases used to verify that the program works correctly
- requirements.txt - Contains the Python libraries needed to run the program
- cd_18_-_water_main_break_20261208.csv - Contains the historical NYC complaint data
- README.md - Provides information about the project and instructions for running it

## Part 1 Requirements

Our project satisfies all 10 core Python engineering requirements across `data_handler.py`, `models.py`, `predictor.py`, `test_prediction.py`, and `main.ipynb`:

1. Two Meaningful Classes with Composition (`models.py` & `predictor.py` — `Pipe`, `Pipe_Network`, `Broken`)
   - `Pipe` represents a single NYC water main pipe and tracks its break dates. `Pipe_Network` uses composition to store and manage a collection of `Pipe` objects while merging duplicates, and `Broken` uses composition to hold a `Pipe_Network` object and score its risk.
2. Two+ Meaningful Functions (`data_handler.py` & `predictor.py` — `import_csv`, `date`, `calculate_break_risk`, `save_to_dict`)
   - Standalone functions handle reusable tasks outside the classes: `import_csv()` loads and validates the NYC dataset, `date()` converts raw timestamps, `calculate_break_risk()` computes the exponential break probability, and `save_to_dict()` organizes pipe records for quick lookup.
3. Two+ Advanced Libraries (`data_handler.py`, `predictor.py`, & `main.ipynb` — `pandas`, `numpy`, `matplotlib`)
   - We use `pandas` for CSV reading/writing and DataFrame handling, `numpy` for vectorized risk matrix calculations and 15-year probability curves, and `matplotlib.pyplot` in `main.ipynb` to graph theoretical vs. actual break probabilities.
4. Two+ Exception Scenarios & Two+ Unit Tests (`predictor.py`, `data_handler.py`, & `test_prediciton.py`)
   - The program handles exceptions such as negative break counts, invalid years, and invalid dates. We use eight Pytest test cases to verify risk calculations, exception handling, duplicate pipes, and historical break counts.
5. Meaningful Data I/O (`data_handler.py` & `predictor.py` — `pd.read_csv`, `df.to_csv`)
   - `import_csv()` reads real NYC Open Data water main break records from `cd_18_-_water_main_break_20261208.csv`, and `Broken.save_csv()` exports the final pipe risk scores, statuses, and remaining lifespan estimates to `prediction.csv`.
6. Two+ Loops (`for` / `while`) & Two+ `if` Statements (`models.py` & `predictor.py`)
   - We use `for` loops to iterate through CSV rows, check for duplicate pipes in `Pipe_Network.add_pipe()`, and score each pipe in `Broken.predict_all()`. We use a `while` loop in `Broken.lifespan()` to count years until cumulative failure risk hits the 80% limit, alongside `if`/`elif`/`else` logic to sort pipes into `HIGH`, `MODERATE`, and `LOW` risk buckets.
7. Two Mutable & Two Immutable Data Types (`models.py` & `predictor.py`)
   - **Mutable:** `list` (`self.dates`, `self.pipes`, `self.high_risk`) and `dict` (`self.pipe_map`, `self.results`).
   - **Immutable:** `str` (`self.pipe_id`, `self.location`, risk labels) and `int`/`float` (`self.base`, `years`, `risk`).
8. `__str__()` Method & Operator Overloading (`models.py` — `Pipe.__str__`, `Pipe_Network.__str__`, `Pipe.__eq__`)
   - Both `Pipe` and `Pipe_Network` implement `__str__()` for readable status printouts, and `Pipe` overloads the equality operator (`__eq__`) so `Pipe_Network.add_pipe()` can detect duplicate pipes by ID and location.
9. Header Information, Docstrings, & Comments (`data_handler.py`, `models.py`, & `predictor.py`)
   - Every Python module includes a top header block (module name, team members, author, course, date, and description), docstrings immediately under every class and function, and inline comments explaining key logic and edge cases.
10. `__name__` Guard (`models.py` & `predictor.py` — `if __name__ == "__main__":`)
    - Our modules include `if __name__ == "__main__":` blocks so each file can be tested locally on sample pipes without executing test code when imported into `main.ipynb`.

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
1. Download and install Python 3.14 and Visual Studio Code if they are not already installed
   
   - Python: https://www.python.org/downloads/
   - VS Code: https://code.visualstudio.com/

3. Open VS Code and install the Python and Jupyter extensions from the Extensions tab

4. Open a terminal and clone the repository using:

   ```
   git clone https://github.com/Mlugo9/Water-Main-Break-Prediction.git
   ```

5. Open the Water-Main-Break-Prediction folder in VS Code by going to File > Open Folder

6. Open a new terminal in VS Code and install the required Python libraries using:

   ```
   python -m pip install -r requirements.txt
   ```

7. Open main.ipynb and click Select Kernel in the top right corner. Select the Python environment where the required libraries were installed. The notebook was configured using Python 3.14.11

8. Click Run All at the top of the notebook. The program will load the dataset, calculate risk predictions, and display the results and graphs

   - The dataset is already included in the repository and does not need to be downloaded separately

9. To run the Pytest test cases open the terminal in VS Code and enter:

   ```
   python -m pytest
   ```
## Data Source

The project uses publicly available NYC complaint data obtained from NYC Open Data.

- Source: [NYC Open Data - Water Main Break](https://data.cityofnewyork.us/Social-Services/cd-18-water-main-break/v8ur-53wt/about_data)
- Dataset file: `cd_18_-_water_main_break_20261208.csv`

The program uses historical complaint dates and incident addresses to analyze reported water main breaks

Prediction records are filtered to include valid dates from 2020 onward. Records with missing addresses are excluded and recurring complaints are grouped by address.

## Data Visualizations
The program generates four graphs using Matplotlib:
- Water main break complaints by year.
- Top 10 locations with the most complaints.
- Distribution of predicted risk levels.
- Cumulative failure probability over 15 years.

## Project Video

[YouTube Unlisted Link](https://www.youtube.com/watch?v=FAC3TMAXUtQ)

## Group Members and Contributions

### Michael Lugo
- Email: mlugo1@stevens.edu
- Stevens ID: 20011746
- Contributions:
  - Developed Pytest test cases
  - Created historical complaint visualizations
  - Developed risk distribution and probability graphs
  - Fixed the grouping of recurring complaints by address
  - Developed project documentation and execution instructions


### Andy Lian

- Email: alian@stevens.edu
- Stevens ID: 20023462
- Contributions:
  - Developed `predictor.py` (`Broken` class, `calculate_break_risk`, and `save_to_dict`)
  - Implemented exponential hazard risk modeling and HIGH/MODERATE/LOW risk classification
  - Built the pipe lifespan estimator and 15-year theoretical vs. actual risk curve generator
  - Added CSV export functionality (`prediction.csv`)
  - Integrated prediction logic into `main.ipynb`

### Jeffrey Ober

- Email: jober@stevens.edu
- Stevens ID: 20020040
- Contributions:
  - Found and cleaned the NYC Water Main Break open-source dataset for direct input into the prediction model
  - Coded `data_handler.py` to import the CSV, parse dates, stream records, and filter entries from 2020 onward
  - Coded `models.py`, defining the `Pipe` and `Pipe_Network` classes and handling duplicate pipe entries
  - Integrated and imported the data and model modules into `main.ipynb`
