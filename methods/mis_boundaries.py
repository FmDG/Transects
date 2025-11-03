import os

import pandas as pd

if not os.path.isdir("data/misc"):
    os.chdir('../..')


# Load the data on MIS Boundaries from the LR04 dataset
mis_boundaries = pd.read_csv("data/misc/MIS_boundaries_LR04.csv")