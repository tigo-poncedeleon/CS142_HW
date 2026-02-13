"""
CMSC 14200, Winter 2026
Homework 5

People Consulted:
   List anyone (other than the course staff) that you consulted about
   this assignment.

Online resources consulted:
   List the URLs of any online resources other than the course text and
   the official Python language documentation that you used to complete
   this assignment.
"""

import pandas as pd

# load data
athlete_data = pd.read_csv("data_olympics/athlete_events.csv")
NOC_name = pd.read_csv("data_olympics/noc_regions.csv")

def filter_data(starting_df: pd.DataFrame) -> pd.DataFrame:
    """
    Filter the DataFrame such that it only contains the data necessary:

    1. Remove the superfluous columns from your DataFrame
    2. Filter only for rows that are from a winter olympic game
    3. Filter only for rows that won medals

    4. Remove any rows that would cause you to over-count the number
       of decorated athletes
    """
    filtered_df = (
        starting_df[["ID", "Name", "Year", "NOC", "Season", "Medal"]]
        .query("Season == 'Winter'")
        .dropna(subset=["Medal"])
        .drop_duplicates(subset=["ID", "Year", "NOC"])
    )
    return filtered_df


def create_medal_data(filtered_df: pd.DataFrame) -> pd.DataFrame:
    """
    Produce a DataFrame where each row should represent the number
    of decorated athletes, from a certain country, in a certain year
    of the winter olympics with the columns Year, NOC, and
    Decorated_Athletes.
    """
    medal_counts = filtered_df.groupby(['Year', 'NOC']).size()
    medal_counts_df = medal_counts.reset_index(name='Decorated_Athletes')
    result_df = medal_counts_df.sort_values(by='Year', ascending=True)

    return result_df



def create_ranking_dict(medal_data: pd.DataFrame) -> dict:
    """
    Create a dictionary to use in the bar chart. The format should be:

    {1924: [
      {'Decorated_Athletes': 31, 'Flag': 'united-kingdom.bmp', 'NOC': 'GBR'},
      {'Decorated_Athletes': 12, 'Flag': 'united-states.bmp', 'NOC': 'USA'},
      {'Decorated_Athletes': 10, 'Flag': 'france.bmp', 'NOC': 'FRA'},
      {'Decorated_Athletes': 9, 'Flag': 'canada.bmp', 'NOC': 'CAN'},
      {'Decorated_Athletes': 9, 'Flag': 'finland.bmp', 'NOC': 'FIN'}
    ]}
    """
    full_data = pd.merge(medal_data, NOC_name, on="NOC", how="left")
    ranking_dict = {}
    full_data = full_data.rename(columns={'image': 'Flag'})

    for year in sorted(full_data['Year'].unique()):
        top_5 = (
            full_data[full_data['Year'] == year]
            .sort_values(by='Decorated_Athletes', ascending=False)
            .head(5)
        )

        ranking_dict[year] = top_5[['Decorated_Athletes', 'Flag', 'NOC']].to_dict(orient='records')

    return ranking_dict

