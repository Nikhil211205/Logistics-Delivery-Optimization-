import pandas as pd


df = pd.read_csv("C:\\Users\\Nikhil\\OneDrive\\Desktop\\Assignment 3\\Delivery_Logistics dataset.csv")
df.columns = df.columns.str.strip()
df = df[["delivery_id", "Distance from warehouse", "Delivery Priority"]]
df = df.rename(columns={"delivery_id": "Location ID"})

priority_map = {"High": 3, "Medium": 2, "Low": 1}
df["Priority_Value"] = df["Delivery Priority"].map(priority_map)

df = df.sort_values(
    by=["Priority_Value", "Distance from warehouse"],
    ascending=[False, False])

agents = {
    "Agent_1": {"tasks": [], "total_distance": 0},
    "Agent_2": {"tasks": [], "total_distance": 0},
    "Agent_3": {"tasks": [], "total_distance": 0},}

for _, row in df.iterrows():
    agent = min(agents, key=lambda x: agents[x]["total_distance"])
    agents[agent]["tasks"].append(row["Location ID"])
    agents[agent]["total_distance"] += row["Distance from warehouse"]


output_data = []

for agent, details in agents.items():
    for task in details["tasks"]:
        output_data.append({
            "Agent": agent,
            "Location ID": task})

output_df = pd.DataFrame(output_data)

print("\nDelivery Plan:")
print(output_df)

print("\nTotal Distance per Agent:")
for agent, details in agents.items():
    print(f"{agent}: {details['total_distance']} km")

print("\nDetailed Delivery Plan:")

detailed_output = []

for agent, details in agents.items():
    for task in details["tasks"]:
        row_data = df[df["Location ID"] == task].iloc[0]

        detailed_output.append({
            "Agent": agent,
            "Location ID": int(task), 
            "Distance": row_data["Distance from warehouse"],
            "Priority": row_data["Delivery Priority"]
        })

detailed_df = pd.DataFrame(detailed_output)
print(detailed_df)