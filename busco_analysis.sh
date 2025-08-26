#!/bin/bash

# Step 1: Run BUSCO on all genome files
for genome in *.fasta; do
    echo "Running BUSCO for $genome..."
    busco -i "$genome" -m genome -l fungi_odb10 -o "busco_${genome%.fasta}" --cpu 16
done

# Step 2: Rename and move each run_fungi_odb10 directory
mkdir -p renamed_busco_runs

for genome in *.fasta; do
    genome_name="${genome%.fasta}"
    busco_output="busco_${genome_name}/run_fungi_odb10"
    
    if [ -d "$busco_output" ]; then
        new_name="renamed_busco_runs/run_${genome_name}"
        mv "$busco_output" "$new_name"
        echo "Renamed $busco_output to $new_name"
    else
        echo "Warning: $busco_output not found for $genome_name"
    fi
done

echo "All BUSCO outputs have been renamed and moved to renamed_busco_runs/"

python script_phylo.py -t 16 -d renamed_busco_runs/ -o out

