import os

entry = "Your session has expired — please log in again to continue being the person you were three minutes ago."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(entry + "\n")
print(entry)
