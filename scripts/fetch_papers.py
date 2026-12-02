"""Download mandatory papers (legally open-access only), write papers/manifest.csv and fetch_report.csv.
PDFs are gitignored. Anything not retrieved stays status=UNVERIFIED."""
import csv, hashlib, pathlib, sys, urllib.request
ROOT = pathlib.Path(__file__).resolve().parents[1]
PAPERS = [
 ("cp_ambiguous_gt", "Conformal Prediction under Ambiguous Ground Truth", "https://arxiv.org/abs/2307.09302", "https://arxiv.org/pdf/2307.09302"),
 ("chaosnli", "What Can We Learn from Collective Human Opinions on NLI Data (ChaosNLI)", "https://aclanthology.org/2020.emnlp-main.734/", "https://aclanthology.org/2020.emnlp-main.734.pdf"),
 ("stop_measuring_calibration", "Stop Measuring Calibration When Humans Disagree", "https://aclanthology.org/2022.emnlp-main.124/", "https://aclanthology.org/2022.emnlp-main.124.pdf"),
 ("dices", "DICES Dataset", "https://arxiv.org/abs/2306.11247", "https://arxiv.org/pdf/2306.11247"),
 ("diversity_aware_annotation", "Diversity-Aware Annotation", "https://aclanthology.org/2024.safety4convai-1.2/", "https://aclanthology.org/2024.safety4convai-1.2.pdf"),
 ("conformal_risk_control", "Conformal Risk Control", "https://arxiv.org/abs/2208.02814", "https://arxiv.org/pdf/2208.02814"),
 ("learn_then_test", "Learn then Test", "https://arxiv.org/abs/2110.01052", "https://arxiv.org/pdf/2110.01052"),
]
# Identity of DICES / Stop-Measuring ids supplied from memory: verify title after extraction.
def main():
    pdf = ROOT/"papers"/"pdf"; pdf.mkdir(parents=True, exist_ok=True)
    man, rep = [], []
    for key, title, url, pdfurl in PAPERS:
        dest = pdf/f"{key}.pdf"; status, note, sha = "UNVERIFIED", "", ""
        try:
            if not dest.exists():
                req = urllib.request.Request(pdfurl, headers={"User-Agent": "research-fetch/0.1"})
                data = urllib.request.urlopen(req, timeout=60).read()
                if not data.startswith(b"%PDF"): raise ValueError("not a PDF")
                dest.write_bytes(data)
            sha = hashlib.sha256(dest.read_bytes()).hexdigest()[:16]; status = "FULLTEXT_DOWNLOADED"
        except Exception as e:
            note = f"{type(e).__name__}: {e}"
        man.append([key, title, url, pdfurl, status, sha])
        rep.append([key, status, dest.stat().st_size if dest.exists() else 0, note])
        print(key, status, note)
    for name, hdr, rows in [("manifest.csv", ["key","title","url","pdf_url","status","sha256_16"], man),
                            ("fetch_report.csv", ["key","status","bytes","note"], rep)]:
        with open(ROOT/"papers"/name, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f); w.writerow(hdr); w.writerows(rows)
if __name__ == "__main__": main()
