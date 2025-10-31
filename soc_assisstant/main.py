import pandas as pd

df = pd.read_csv("D:\CyberSec\soc_assisstant\data\cybersecurity_attacks.csv")
print(df.head())
print(df.info())
print(df.describe())


df['Timestamp'] = pd.to_datetime(df['Timestamp'])

df['Alerts/Warnings'] = df['Alerts/Warnings'].fillna("None")
df['Malware Indicators'] = df['Malware Indicators'].fillna("None")
df['Proxy Information'] = df['Proxy Information'].fillna("None")
df['Firewall Logs'] = df['Firewall Logs'].fillna("None")
df['IDS/IPS Alerts'] = df['IDS/IPS Alerts'].fillna("None")

playbook_cols = ['Attack Type', 'Attack Signature', 'Action Taken', 'Severity Level', 'Alerts/Warnings', 'Malware Indicators']
playbooks_df = df[playbook_cols]


import os

os.makedirs("data/playbooks", exist_ok=True)

for i, row in playbooks_df.iterrows():
    fname = f"data/playbooks/incident_{i}.txt"
    with open(fname, "w", encoding="utf-8") as f:
        f.write(f"Attack Type: {row['Attack Type']}\n")
        f.write(f"Attack Signature: {row['Attack Signature']}\n")
        f.write(f"Severity Level: {row['Severity Level']}\n")
        f.write(f"Action Taken: {row['Action Taken']}\n")
        f.write(f"Alerts/Warnings: {row['Alerts/Warnings']}\n")
        f.write(f"Malware Indicators: {row['Malware Indicators']}\n")
