import pandas as pd

# Load Excel file
df = pd.read_excel("data.xlsx")
print(df.head())
print("\nDataset Information")
print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")
print("\nColumns:")
print(df.columns.tolist())

def smart_search():

    print("\n=== Smart Data Assistant ===")

    query = input("Enter search keyword: ")

    results = df[
        df.apply(
            lambda row: row.astype(str).str.contains(query, case=False).any(),
            axis=1
        )
    ]

    if not results.empty:

        print("\nSearch Results:")
        print(results.to_string(index=False))

        print(f"\nTotal Records Found: {len(results)}")

        # Save results
        results.to_excel("search_results.xlsx", index=False)

        print("\nResults saved to search_results.xlsx")

    else:
        print("\nNo matching records found.")

if __name__ == "__main__":
    smart_search()
    