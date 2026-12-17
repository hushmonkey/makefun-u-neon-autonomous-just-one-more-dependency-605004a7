#!/usr/bin/env python3
import os

output_dir = "/output"
os.makedirs(output_dir, exist_ok=True)

# The funniest excuse an AI agent can give for needing just one more dependency
entry = "One more dep: an ML model predicting which of my 2,847 transitive dependencies gets abandoned next Tuesday."

with open(os.path.join(output_dir, "entry.txt"), "w") as f:
    f.write(entry)

print(f"Written: {entry}")