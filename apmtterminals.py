import requests
from bs4 import BeautifulSoup
import pandas as pd

# URL of the page to be scraped
url = 'https://www.apmterminals.com/en/tools/service-locator'

# Send a GET request to the website
response = requests.get(url)

# Parse the HTML content of the page using BeautifulSoup
soup = BeautifulSoup(response.text, 'html.parser')

# Assuming there's a structured way to identify terminals and countries, for example, <div class="terminal" data-country="CountryName">
terminals = soup.find_all('div', class_='terminal')

# Extract terminal names and countries into a list
terminal_list = [{'Country': terminal['data-country'], 'Terminal': terminal.text.strip()} for terminal in terminals]

# Convert the list to a DataFrame for easier manipulation and output
df = pd.DataFrame(terminal_list)

# Sort the DataFrame by country
df_sorted = df.sort_values(by=['Country'])

# Output the result
print(df_sorted.to_string(index=False))
