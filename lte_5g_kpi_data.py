import pandas as pd

# Simulated LTE & 5G KPI dataset
data = [
    {"Site_ID":"S001","Technology":"4G LTE","Latency":45,"Throughput":55,"Packet_Loss":1.2,"Availability":99.1,"Call_Drop_Rate":1.5},
    {"Site_ID":"S002","Technology":"5G NR","Latency":12,"Throughput":145,"Packet_Loss":0.4,"Availability":99.8,"Call_Drop_Rate":0.5},
    {"Site_ID":"S003","Technology":"4G LTE","Latency":130,"Throughput":20,"Packet_Loss":6.2,"Availability":93.2,"Call_Drop_Rate":7.1},
    {"Site_ID":"S004","Technology":"5G NR","Latency":18,"Throughput":160,"Packet_Loss":0.6,"Availability":99.7,"Call_Drop_Rate":0.7},
    {"Site_ID":"S005","Technology":"4G LTE","Latency":75,"Throughput":40,"Packet_Loss":3.1,"Availability":96.5,"Call_Drop_Rate":3.2},
    {"Site_ID":"S006","Technology":"5G NR","Latency":15,"Throughput":155,"Packet_Loss":0.5,"Availability":99.6,"Call_Drop_Rate":0.6},
]

# Convert to DataFrame
df = pd.DataFrame(data)

# Save as CSV
df.to_csv("lte_5g_kpi_data.csv", index=False)
print("Dataset saved as lte_5g_kpi_data.csv")
