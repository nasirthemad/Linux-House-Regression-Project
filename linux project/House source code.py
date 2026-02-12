import pandas as pd

# Load the dataset
file_path = "house_DC_VA_0.csv"
data = pd.read_csv(file_path)

# Display the first few rows of the dataframe and its column names
data.head(), data.columns

# Function to convert price strings to numeric values
def convert_price(price):
    if pd.isna(price):
        return None
    price = price.replace('$', '').replace(',', '')
    if 'K' in price:
        price = float(price.replace('K', '')) * 1000
    elif 'M' in price:
        price = float(price.replace('M', '')) * 1000000
    return float(price)


# Function to convert percentage strings to numeric values
def convert_percentage(perc):
    if pd.isna(perc) or perc == "NaN%":
        return None
    perc = perc.replace('%', '')
    return float(perc)

# Check and convert 'New Listings' data to numeric if necessary
data['New Listings Numeric'] = pd.to_numeric(data['New Listings'].str.replace(',', ''))

# Calculate the total number of new listings for each region
total_new_listings = data.groupby('Region')['New Listings Numeric'].max()

# Find the region with the highest number of new listings
loc_mList = total_new_listings.idxmax()
mList = total_new_listings.max()


# Apply the conversion function to the 'Median Sale Price YoY' column
data['Median Sale Price YoY Numeric'] = data['Median Sale Price YoY '].apply(convert_percentage)

# Calculate the maximum yearly price increase for each region
max_yearly_increase = data.groupby('Region')['Median Sale Price YoY Numeric'].max()

# Find the region with the highest yearly price increase
loc_hYearP = max_yearly_increase.idxmax()
hYearP = max_yearly_increase.max()



# Calculate the Minimum yearly price increase for each region
min_yearly_increase = data.groupby('Region')['Median Sale Price YoY Numeric'].min()

# Find the region with the lowest yearly price increase
Loc_lYearP = min_yearly_increase.idxmin()
lYearP = min_yearly_increase.min()


# Apply the conversion function to the Median Sale Price column
data['Median Sale Price Numeric'] = data['Median Sale Price'].apply(convert_price)


region_median_prices = data.groupby('Region')['Median Sale Price Numeric'].median()

# Find the region with the highest median price
loc_hMed = region_median_prices.idxmax()
hMed = region_median_prices.max()

# Find the region with the lowest median price
loc_lMed = region_median_prices.idxmin()
lMed = region_median_prices.min()





print("Which place has the highest median price?\n", loc_hMed)
print("What is the highest median price?\n", "$",hMed)
print("Which place has the lowest median price?\n", loc_lMed)
print("What is the lowest median price?\n","$",lMed)
print("Which region has the highest yearly price increase?\n", loc_hYearP," $",hYearP)
print("Which place has the highest number of listings of houses?\n", loc_mList, mList)
print("Which region has the lowest yearly price increase?\n", Loc_lYearP," $",lYearP)


#Which place has the highest median price?
# Braddock, VA

#What is the highest median price?
# $ 765000.0

#Which place has the lowest median price?
# Abbs Valley, VA

#What is the lowest median price?
# $ 21000.0

#Which region has the highest yearly price increase?
# Bath County, VA  $ 9479.5

#Which place has the highest number of listings of houses?
# Alexandria, VA 1059.0

#Which region has the lowest yearly price increase?
#Bath County, VA  $ -94.8
