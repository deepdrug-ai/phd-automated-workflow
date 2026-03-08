from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd
from sklearn.ensemble import RandomForestClassifier


def build_features(smiles: pd.Series) -> pd.DataFrame:
    s = smiles.fillna("")
    return pd.DataFrame({
        "length": s.str.len(),
        "n_count": s.str.count("N"),
        "o_count": s.str.count("O"),
        "ring": s.str.count("1"),
    })


def run(input_path: str, outdir: str) -> None:
    df = pd.read_csv(input_path)
    if not {"smiles", "active"}.issubset(df.columns):
        raise ValueError("Input must contain columns: smiles, active")

    X = build_features(df["smiles"])
    y = df["active"].astype(int)

    model = RandomForestClassifier(n_estimators=200, random_state=42, class_weight="balanced")
    model.fit(X, y)

    scored = df.copy()
    scored["score"] = model.predict_proba(X)[:, 1]
    scored = scored.sort_values("score", ascending=False)

    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    scored.to_csv(out / "ranked_results.csv", index=False)

    summary = {
        "n_samples": int(len(scored)),
        "top_score": float(scored["score"].max()),
        "mean_score": float(scored["score"].mean()),
    }
    (out / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--outdir", required=True)
    args = parser.parse_args()
    run(args.input, args.outdir)
