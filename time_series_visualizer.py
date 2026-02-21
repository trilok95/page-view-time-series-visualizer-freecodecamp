import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

df = pd.read_csv('fcc-forum-pageviews.csv')

# print info of data frame
# df.info()

# Clean data
df = df[(df['value']>df['value'].quantile(0.025)) &
       ((df['value']<df['value'].quantile(0.975)))]

# Convert date column to datetime dataType
df['date'] = pd.to_datetime(df['date']);

df['year'] = df['date'].dt.year
df['month'] = df['date'].dt.month_name()
df['month_num'] = df['date'].dt.month


def draw_line_plot():
    #draw line plot
    # setting figure size 
    fig = plt.figure(figsize=(12, 6))
    # drowing line plot using matlplotlib
    plt.plot(df['date'], df['value'])
    plt.xlabel('Date')
    plt.ylabel('Page Views')
    plt.title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')

    # saving figure in png formate
    fig.savefig('line_plot.png')
    return fig

def draw_bar_plot():
    # draw bar plot

       # Copy and modify data for monthly bar plot
    df_bar = df.copy(deep=True)

    # fig = plt.figure(figsize=(12, 6))
    
    print(df_bar)
    months = ["January", "February", "March", "April", "May", "June", "July", "August",
              "September", "October", "November", "December"]
    
    df_bar_pivot = pd.pivot_table(
        df_bar,
        values="value",
        index="year",
        columns="month",
        aggfunc="mean"
    )

    df_bar_pivot =df_bar_pivot[months]

    fig = df_bar_pivot.plot(kind='bar').get_figure()

    plt.xlabel('Years')
    plt.ylabel('Average Page Views')
    plt.legend(title='Months')
    plt.tight_layout()
    plt.show()
    
    fig.savefig('bar_plot.png')
    return fig



def draw_box_plot():
    # Prepare data for box plots (this part is done!)
    df_box = df.copy()
    df_box.reset_index(inplace=True)
    df_box['year'] = [d.year for d in df_box.date]
    df_box['month'] = [d.strftime('%b') for d in df_box.date]
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug",
              "Sep", "Oct", "Nov", "Dec"]
    df_box['month'] = pd.Categorical(df_box['month'], categories=months)

    # Draw box plots (using Seaborn)
    fig, ax = plt.subplots(1,2,figsize=(18,6))
    plt.subplot(1, 2, 1)
    sns.boxplot(x=df_box['year'], y=df_box['value']).get_figure()
    plt.title('Year-wise Box Plot (Trend)')
    plt.xlabel('Year')
    plt.ylabel('Page Views')
    plt.subplot(1, 2, 2)
    sns.boxplot(x=df_box['month'], y=df_box['value']).get_figure()
    plt.title('Month-wise Box Plot (Seasonality)')
    plt.xlabel('Month')
    plt.ylabel('Page Views')

    # Save image and return fig (don't change this part)
    fig.savefig('box_plot.png')
    return fig
