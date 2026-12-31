import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'])

    # Create first line of best fit
    res_1 = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    x_pred_1 = pd.Series(range(1880, 2051))
    y_pred_1 = res_1.slope * x_pred_1 + res_1.intercept
    plt.plot(x_pred_1, y_pred_1, 'r', label = '1880 - 2050 Trend')

    # Create second line of best fit
    df_recent = df[df['Year']>=2000]
    res_2 = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    x_pred_2 = pd.Series(range(2000, 2051))
    y_pred_2 = res_2.slope * x_pred_2 + res_2.intercept
    plt.plot(x_pred_2, y_pred_2, 'g', label = '2000 - 2050 Trend')

    # Add labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()