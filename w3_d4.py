import pandas as pd

customers = pd.read_csv("C:/Users/User/Downloads/customers.csv")
missing_customer_info = customers.isna().sum()

# in my opinion the most important information is about id and name. and we can see that in those cases we
# do not have missing values. I can say that we can leave missing values

customers['full_name'] = (customers['full_name'].str.strip().str.split().str.join(" ").str.title())
customers[["first_name", "last_name"]] = customers['full_name'].str.split(n=1, expand=True)

customers['email'] = customers['email'].str.strip().str.lower()
customers[['username', 'domain']] = customers['email'].str.split("@", n=1, expand=True)
customers_per_domain = customers['domain'].value_counts()

customers['segment'] = customers['segment'].fillna('Unknown')

digits = customers['phone'].str.replace(r"\D", "", regex=True)
customers['phone'] = "+380" + digits.str[-9:].where(digits.str.len() >= 9)

if __name__ == "__main__":
    print("Missing values per column:\n", missing_customer_info)
    print("\nCustomers per email domain:\n", customers_per_domain)
    print("\nCleaned customers table:\n", customers)

