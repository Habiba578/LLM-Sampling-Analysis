
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "results/laptop_test.csv"
d = pd.read_csv(path, keep_default_na=False)

print("File:", path)
print("Rows:", len(d))
print("Rows with an error:", (d["error"].astype(str) != "").sum())
print("Empty responses:", (d["response"].astype(str).str.strip() == "").sum())
if "machine" in d.columns:
    print("Machine label:", d["machine"].unique().tolist())
print("Models:", d["model"].unique().tolist())
print("Configs:", sorted(d["config_id"].unique()), "| Prompts:", sorted(d["prompt_id"].unique()))
print()
d["time_sec"] = pd.to_numeric(d["time_sec"], errors="coerce")
print("Time per call (seconds):")
print(d.groupby("model")["time_sec"].agg(["count", "median", "mean", "max"]).round(2).to_string())
print("Slowest call:", round(d["time_sec"].max(), 1), "s (usually the first call = model loading)")
print()
print("Sample responses:")
for _, r in d.sample(min(4, len(d)), random_state=1).iterrows():
    print(f"- [{r['model']} {r['prompt_id']} {r['config_id']}] {str(r['response'])[:160]!r}")