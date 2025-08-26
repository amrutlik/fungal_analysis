import re
import pandas as pd

# Initialize containers
records = []

# Read the input BUSCO combined summary
with open("busco_combined_summary.txt", "r") as f:
    lines = f.readlines()

sample_id = None
for i, line in enumerate(lines):
    # Detect sample block start
    if "Summarized benchmarking in BUSCO notation for file" in line:
        sample_path = line.strip().split("for file")[-1].strip()
        sample_id = sample_path.split("/")[-1].replace(".fasta", "")
    
    # Extract BUSCO summary line (e.g., C:95.7%[S:95.6%,D:0.1%],F:0.3%,M:4.0%,n:758)
    if line.strip().startswith("C:"):
        match = re.match(
            r"C:(?P<C>[\d.]+)%\[S:(?P<S>[\d.]+)%,D:(?P<D>[\d.]+)%\],F:(?P<F>[\d.]+)%,M:(?P<M>[\d.]+)%,n:(?P<n>\d+)",
            line.strip()
        )
        if match and sample_id:
            data = match.groupdict()
            record = {
                "Sample_ID": sample_id,
                "Complete BUSCOs (C)": f"{data['C']}%",
                "Complete and single-copy BUSCOs (S)": f"{data['S']}%",
                "Complete and duplicated BUSCOs (D)": f"{data['D']}%",
                "Fragmented BUSCOs (F)": f"{data['F']}%",
                "Missing BUSCOs (M)": f"{data['M']}%",
                "Total BUSCO groups searched": int(data["n"])
            }
            records.append(record)

# Convert to DataFrame and save
df = pd.DataFrame(records)
df.to_csv("busco_summary.tsv", sep="\t", index=False)

