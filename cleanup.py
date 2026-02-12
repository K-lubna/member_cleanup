import pandas as pd

# READ FILE
df = pd.read_excel("signup.xls", engine="xlrd")

# SPLIT SINGLE COLUMN INTO MULTIPLE
single_col = df.columns[0]
df = df[single_col].astype(str).str.split(",", expand=True)

df.columns = ["name", "email", "signup_date", "plan", "notes", "extra"]
df = df.drop(columns=["extra"])

# FIX MISPLACED EMAIL ROWS
mask = ~df["email"].str.contains("@", na=False)

df.loc[mask, "name"] = df.loc[mask, "name"] + " " + df.loc[mask, "email"]
df.loc[mask, "email"] = df.loc[mask, "signup_date"]
df.loc[mask, "signup_date"] = df.loc[mask, "plan"]
df.loc[mask, "plan"] = df.loc[mask, "notes"]
df.loc[mask, "notes"] = ""

# -------- DATE CLEANING --------
df["signup_date"] = df["signup_date"].astype(str).str.strip()

df["signup_date"] = pd.to_datetime(
    df["signup_date"],
    errors="coerce",
    format="mixed"
)

df["signup_date"] = df["signup_date"].dt.strftime("%Y-%m-%d")
# -------------------------------

# REMOVE DUPLICATE EMAILS
df = df.drop_duplicates(subset="email", keep="first")

# REMOVE TEST / IGNORE ROWS
df = df[~df["notes"].str.contains("IGNORE", na=False)]

# STANDARDIZE NAMES
df["name"] = df["name"].str.replace("4", "a", regex=False)
df["name"] = df["name"].str.title()

# RESET INDEX AFTER CLEANING
df = df.reset_index(drop=True)

# SAVE CLEAN FILE
df.to_excel("clean_signup.xlsx", index=False)

print("Cleaned Data:")
print(df)
print("\nColumns:", df.columns)
print("\nClean file saved as clean_signup.xlsx")
