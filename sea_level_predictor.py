import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'])

    # Create first line of best fit (entire dataset)
    linregress_all = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    years_all = range(1880, 2051)
    line_all = [linregress_all.slope * year + linregress_all.intercept for year in years_all]
    plt.plot(years_all, line_all, 'r')

    # Create second line of best fit (from year 2000)
    df_2000 = df[df['Year'] >= 2000]
    linregress_2000 = linregress(df_2000['Year'], df_2000['CSIRO Adjusted Sea Level'])
    years_2000 = range(2000, 2051)
    line_2000 = [linregress_2000.slope * year + linregress_2000.intercept for year in years_2000]
    plt.plot(years_2000, line_2000, 'g')

    # Add labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')

    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()