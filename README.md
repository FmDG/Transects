# Transects

[![DOI](https://zenodo.org/badge/1088743320.svg)](https://doi.org/10.5281/zenodo.17513045)


## Overview
Transects is a Python-based tool designed to generate a series of transects using Gaussian error propagation techniques.
It aggregates values across specified Marine Isotope Stage (MIS) intervals, providing a robust framework for analyzing 
paleoclimatic data. This project is particularly useful for researchers working in geosciences, paleoclimatology, or 
any field that involves temporal data analysis across MIS intervals.

## Features

- Generates transects based on user-defined parameters
- Applies Gaussian error propagation to ensure statistical robustness
- Aggregates data across multiple MIS intervals
- Outputs visualizations and summary statistics

## Requirements
Before running the code, ensure the following Python packages are installed:

- matplotlib
- pandas
- numpy

You can install them using pip:
`pip install matplotlib pandas numpy`

## Usage

To run the program, execute the main.py script:

`python main.py`

Make sure your input data is correctly formatted and located in the expected directory (details can be found in the script or accompanying documentation).
## File Structure
transects/
- main.py               # Entry point for running the analysis
- data/                 # Directory for input data files
- methods/              # Directory for analysis files
- README.md             # Project documentation

# Notes

The Gaussian error propagation method assumes normally distributed uncertainties.
MIS intervals should be clearly defined in the input data for accurate aggregation.

# License
This project is released under the MIT License.
