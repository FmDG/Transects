import os

from pandas import read_csv

if not os.path.isdir("data/core_data"):
    os.chdir('../..')

# Load the Nd Isotope datasets
nd_925 = read_csv("data/core_data/925_Nd.csv").dropna(subset='eNd')
nd_927 = read_csv("data/core_data/927_Nd.csv").dropna(subset='eNd')
nd_929 = read_csv("data/core_data/929_Nd.csv").dropna(subset='eNd')

# Nd isotope data from Kirby et al., 2020 and Lang et al., 2016
nd_U1313 = read_csv("data/core_data/1313_Nd.csv")