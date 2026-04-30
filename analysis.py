import pandas as pd

try:
    df = pd.read_csv("tokens.csv")
    print("File loaded successfully!\n")
except Exception as e:
    print("Error loading file:", e)
    exit()

# Group and count tokens
token_count = df.groupby("line_number").size().reset_index(name="Token_Count")

threshold = 4

token_count["Token_Density"] = token_count["Token_Count"]
token_count["Is_Token_Heavy"] = token_count["Token_Density"] > threshold

print(token_count)
token_count.to_csv("output.csv", index=False)