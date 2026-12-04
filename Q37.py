# Creating a dictionary of countries and capitals

countries = {
    "India": "New Delhi",
    "USA": "Washington, D.C.",
    "France": "Paris",
    "Japan": "Tokyo",
    "Australia": "Canberra"
}

# Displaying the dictionary

print("Countries and Their Capitals:")

for country, capital in countries.items():
    print(country, ":", capital)