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

The project uses publicly available NYC complaint data obtained from NYC Open Data

- Source: 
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

YouTube Unlisted Link:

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
- Stevens ID:** 20020040
- Contributions:
  - Found and cleaned the NYC Water Main Break open-source dataset for direct input into the prediction model
  - Coded `data_handler.py` to import the CSV, parse dates, stream records, and filter entries from 2020 onward
  - Coded `models.py`, defining the `Pipe` and `Pipe_Network` classes and handling duplicate pipe entries
  - Integrated and imported the data and model modules into `main.ipynb`
