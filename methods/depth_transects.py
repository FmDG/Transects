# Import necessary libraries
import matplotlib.pyplot as plt  # For plotting
import pandas as pd  # For handling tabular data
import numpy as np  # For numerical operations
from random import gauss  # For generating random numbers with Gaussian distribution

# Import custom modules
import methods.nd_data as nd_data  # Contains neodymium isotope datasets
from methods.mis_boundaries import mis_boundaries  # Contains age boundaries for Marine Isotope Stages (MIS)

# Define a color palette for plotting
colours = ['#1b9e77', '#d95f02', '#7570b3', '#e7298a', '#66a61e', '#e6ab02']


def return_interval_data(interval: str, nd_dataset: pd.DataFrame):
    """
    Extracts eNd and 2sd values from a dataset for a given MIS interval.
    Filters the dataset based on age boundaries defined in mis_boundaries.
    """
    interval_data = mis_boundaries.loc[mis_boundaries.interval == interval]
    age_start = interval_data.age_start.values[0]
    age_end = interval_data.age_end.values[0]

    # Return filtered dataset with only 'eNd' and '2sd' columns, excluding missing values
    return nd_dataset.loc[nd_dataset.age_ka.between(age_start, age_end)].loc[:, ['eNd', '2sd']].dropna()


def error_propagation(interval: str, nd_dataset: pd.DataFrame, iterations: int = 10000):
    """
    Simulates measurement uncertainty by generating random values using Gaussian distribution.
    Each value is sampled using the mean (eNd) and half of the 2sd as standard deviation.
    """
    interval_data = return_interval_data(interval, nd_dataset)
    random_values = []

    for i in range(iterations):
        for j in range(len(interval_data.eNd.values)):
            random_values.append(gauss(interval_data.eNd.values[j], (interval_data['2sd'].values[j] / 2)))

    return random_values


def generate_depth_transects(interval: str, ax: plt.axis, formatting: str = 'box'):
    """
    Generates depth transects for a single MIS interval using either boxplot or violin plot.
    Applies error propagation to three datasets (925, 927, 929).
    """
    iterations = 10000
    random_925_values = error_propagation(interval, nd_data.nd_925, iterations)
    random_927_values = error_propagation(interval, nd_data.nd_927, iterations)
    random_929_values = error_propagation(interval, nd_data.nd_929, iterations)

    selected_nd = [random_925_values, random_927_values, random_929_values]

    if formatting == 'box':
        ax.boxplot(x=selected_nd, orientation='horizontal', positions=[3042, 3313, 4357], manage_ticks=False,
                   widths=200, sym='')
    elif formatting == 'violin':
        parts = ax.violinplot(selected_nd, positions=[3042, 3313, 4357], orientation='horizontal', widths=1200,
                              side='low',
                              showextrema=False, showmeans=False)
        for i in range(len(parts['bodies'])):
            parts['bodies'][i].set_facecolor(colours[i])
    else:
        return ValueError("Generate Depth Transects can only have values of 'box' or 'violin'")

    return ax


def generate_combined_depth_transects(intervals: list, ax: plt.axis, formatting: str = 'box', means: bool = False,
                                      include_u1313: bool = False):
    """
    Combines multiple MIS intervals into a single depth transect plot.
    Optionally includes U1313 dataset and mean values.
    """
    iterations = 10000
    random_925_values = []
    random_927_values = []
    random_929_values = []
    random_U1313_values = []

    # Aggregate random values across all intervals
    for interval in intervals:
        random_925_values += error_propagation(interval, nd_data.nd_925, iterations)
        random_927_values += error_propagation(interval, nd_data.nd_927, iterations)
        random_929_values += error_propagation(interval, nd_data.nd_929, iterations)
        random_U1313_values += error_propagation(interval, nd_data.nd_U1313, iterations)

    selected_nd = [random_925_values, random_927_values, random_929_values]
    positions = [3042, 3313, 4357]

    if include_u1313:
        selected_nd.append(random_U1313_values)
        positions.append(3414)

    if formatting == 'box':
        ax.boxplot(x=selected_nd, orientation='horizontal', positions=positions, manage_ticks=False, widths=200, sym='')
    elif formatting == 'violin':
        parts = ax.violinplot(selected_nd, positions=positions, orientation='horizontal', widths=1200, side='low',
                              showextrema=False, showmeans=False)
        for i in range(len(parts['bodies'])):
            parts['bodies'][i].set_facecolor(colours[i])
    else:
        return ValueError("Generate Depth Transects can only have values of 'box' or 'violin'")

    # Optionally plot mean values as dashed lines
    if means:
        ax.plot([np.mean(random_925_values), np.mean(random_927_values), np.mean(random_929_values)],
                [3042, 3313, 4357], ls='--')

    return ax


def combined_depth_transects(save_fig: bool = False, formatting: str = 'box', means: bool = False,
                             include_1313: bool = False, fig_name: str = "Plio_Pleistocene_combi_depth_transects"):
    """
    Creates a 2x2 subplot figure showing depth transects for different climate intervals.
    Can save the figure or display it.
    """
    fig, axs = plt.subplots(
        nrows=2,
        ncols=2,
        sharex='all',
        sharey='all',
        figsize=(10, 8)
    )

    # Assign plots to each subplot
    axs[0, 0] = generate_combined_depth_transects(['95', '97', '99'], axs[0, 0], formatting, means, include_1313)
    axs[1, 0] = generate_combined_depth_transects(['96', '98', '100'], axs[1, 0], formatting, means, include_1313)
    axs[0, 1] = generate_combined_depth_transects(['KM3', 'KM5'], axs[0, 1], formatting, means, include_1313)
    axs[1, 1] = generate_combined_depth_transects(['KM2', 'KM4'], axs[1, 1], formatting, means, include_1313)

    # Set axis labels and titles
    axs[0, 0].set(ylim=[4500, 2000], title='Pleistocene Interglacials', xlim=[-13.5, -8.5], ylabel='Depth (m)')
    axs[1, 0].set(title='Pleistocene Glacials', xlabel=r'$\varepsilon_\text{Nd}$', ylabel='Depth (m)',
                  xlim=[-13.5, -8.5])
    axs[0, 1].set(ylim=[4500, 2000], title='Pliocene Interglacials', xlim=[-13.5, -8.5])
    axs[1, 1].set(ylim=[4500, 2000], xlabel=r'$\varepsilon_\text{Nd}$', title='Pliocene Glacials', xlim=[-13.5, -8.5])

    # Add secondary axes for clarity
    for i in [0, 1]:
        secax = axs[i, 1].secondary_yaxis('right')
        secax.set(ylabel='Depth (m)')
        secax = axs[0, i].secondary_xaxis('top')
        secax.set(xlabel=r'$\varepsilon_\text{Nd}$')

    # Save or show the figure
    if save_fig:
        plt.savefig(f'figures/Transects/{fig_name}.pdf', dpi=300, format='pdf')
    else:
        plt.show()