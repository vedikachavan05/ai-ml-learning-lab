#importing necessary libraries required for web scrapping 
#Vedika:Web Scrapping is technique for data acquisition(collecting data) from web sites 
import requests
from bs4 import BeautifulSoup
import pandas as pd


#sending an http request to the website 
#Vedika:Here for demo take website which has table in it either it will though an error for find_all function
url = 'https://www.scrapethissite.com/pages/forms/'  # Replace with the URL of the website you want to scrape
response = requests.get(url)

# Check if the request was successful
if response.status_code == 200:
    print('Request successful!')
else:
    print('Failed to retrieve the webpage')


#parsing  the html content 

soup = BeautifulSoup(response.content, 'html.parser')

# Print the title of the webpage to verify
print(soup.title.text)

# Extract the data you need 
#Vedika:this is a demo data collecting 
# Find the table containing the data
#table = soup.find('table', {'id': 'data-table'})  # Replace 'data-table' with the actual id or class of the table
tables = soup.find_all('table')#Vedika:finds all table on webpage
print(len(tables))

'''
Imagine you have a box containing one book.
- tables = the entire box (a list).
- tables[0] = the first book inside the box (the actual table).
'''
# Extract table rows
table=tables[0]#get the first table
rows = table.find_all('tr')

# Loop through the rows and extract data
data = []
for row in rows:
    cols = row.find_all(['th','td'])#has heading columns and then next columns too
    print(row)
    print("Number of td elements:", len(cols))
    cols = [col.text.strip() for col in cols]
    data.append(cols)


#checking the first of df and how many values 
print(data[0])
print(len(data[0]))
# Convert the data into a pandas DataFrame for easier manipulation
#df = pd.DataFrame(data, columns=['Column1', 'Column2', 'Column3'])  # Replace with actual column names
df = pd.DataFrame(data[1:], columns=data[0])#Vedika:teh table contains 9 columns
# Display the scraped data
print(df)