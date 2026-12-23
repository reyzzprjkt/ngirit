#!/usr/bin/env python3
"""Benchmark Ngirit: agent yang sama, dengan vs tanpa skill.

Prompt dikirim lewat stdin ke perintah agent, stdout = jawaban.
Contoh:
  python3 run.py --cmd "claude -p"
  python3 run.py --cmd "codex exec -"
  python3 run.py --score-only   # hitung ulang dari results/ yang sudah ada

PERINGATAN: blok kode dari jawaban agent DIJALANKAN pakai node, termasuk
saat --score-only membaca results/. Tes jalan dengan permission model
Node (--permission: baca/tulis file, child process, worker, addon
ditolak), env kosong, dan cwd folder sementara. Tapi permission model
Node TIDAK memblokir jaringan, dan Node lama tanpa --permission jalan
tanpa pembatasan itu (ada peringatan di stderr). Jangan nilai hasil dari
sumber tak tepercaya di mesin utama — pakai VM/container sekali pakai.

Diukur: karakter, kata, baris kode, durasi, lulus tes (blok ```js pertama
dijalankan pakai node + tes di tasks.json). Token persis tergantung
tokenizer tiap model; karakter/kata dilaporkan apa adanya, bukan diklaim
sebagai token.
"""
import argparse, json, os, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path

# which() menghormati PATHEXT Windows: shim .cmd (Volta/nvm-windows)
# ketemu, bukan cuma node.exe. Tanpa ini tes gagal diam-diam di Windows.
NODE = shutil.which("node")
# env kosong total bikin shim Windows mati (butuh PATH/ComSpec/SystemRoot);
# wariskan yang minimal itu saja, tetap tanpa env user lain.
TEST_ENV = {k: os.environ[k] for k in
            ("PATH", "SystemRoot", "ComSpec", "TEMP", "TMP")
            if k in os.environ} if os.name == "nt" else {}

ROOT = Path(__file__).parent
TASKS = json.loads((ROOT / "tasks.json").read_text())
SKILL = (ROOT.parent / "skills/ngirit/SKILL.md").read_text()


def code_block(text):
    blocks = re.findall(r"```(?:js|javascript)?\n(.*?)```", text, re.S)
    for b in blocks:  # blok fungsi utama, bukan contoh pemakaian
        if "function " in b or "=>" in b:
            return b
    return blocks[0] if blocks else ""


_permission = None


def node_permission():
    """True kalau node mendukung --permission (Node >= 22)."""
    global _permission
    if not NODE and _permission is None:
        _permission = False
        print("peringatan: node tidak ditemukan di PATH, semua tes "
              "dihitung gagal", file=sys.stderr)
    if not NODE:
        return False
    if _permission is None:
        try:
            r = subprocess.run([NODE, "--permission", "-e", ""],
                               capture_output=True, timeout=10)
            _permission = r.returncode == 0
        except Exception:
            _permission = False
        if not _permission:
            print("peringatan: node tanpa --permission, tes jalan tanpa "
                  "pembatasan file/child-process", file=sys.stderr)
    return _permission


def run_test(task, answer):
    code = code_block(answer)
    if not code or not NODE:
        return False
    cmd = [NODE] + (["--permission"] if node_permission() else []) + \
        ["-e", code + "\n" + task["test"]]
    try:
        with tempfile.TemporaryDirectory() as tmp:
            r = subprocess.run(cmd, capture_output=True, text=True,
                               timeout=10, cwd=tmp, env=TEST_ENV)
        return r.returncode == 0
    except Exception:
        return False


def metrics(task, answer, seconds=None):
    code = code_block(answer)
    return {
        "id": task["id"],
        "chars": len(answer),
        "words": len(answer.split()),
        "code_lines": len([l for l in code.splitlines() if l.strip()]),
        "seconds": round(seconds, 1) if seconds is not None else None,
        "test_pass": run_test(task, answer),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cmd", help="perintah agent, prompt via stdin")
    ap.add_argument("--score-only", action="store_true")
    args = ap.parse_args()
    if not args.cmd and not args.score_only:
        sys.exit("butuh --cmd atau --score-only")

    report = {}
    for mode in ("baseline", "ngirit"):
        out_dir = ROOT / "results" / mode
        out_dir.mkdir(parents=True, exist_ok=True)
        rows = []
        for task in TASKS:
            f = out_dir / f"{task['id']}.md"
            seconds = None
            if args.cmd:
                prompt = task["prompt"]
                if mode == "ngirit":
                    prompt = SKILL + "\n\n---\n\n" + prompt
                t0 = time.time()
                r = subprocess.run(args.cmd, shell=True, input=prompt,
                                   capture_output=True, text=True, timeout=600)
                seconds = time.time() - t0
                f.write_text(r.stdout)
            if not f.exists():
                sys.exit(f"belum ada hasil: {f}")
            rows.append(metrics(task, f.read_text(), seconds))
        report[mode] = rows

    (ROOT / "results/metrics.json").write_text(json.dumps(report, indent=2))
    print(f"{'tugas':14} {'kata base':>9} {'kata ngirit':>11} {'kode base':>9} "
          f"{'kode ngirit':>11} {'tes base':>8} {'tes ngirit':>10}")
    for b, n in zip(report["baseline"], report["ngirit"]):
        print(f"{b['id']:14} {b['words']:>9} {n['words']:>11} {b['code_lines']:>9} "
              f"{n['code_lines']:>11} {str(b['test_pass']):>8} {str(n['test_pass']):>10}")
    for key in ("words", "chars", "code_lines"):
        tb = sum(r[key] for r in report["baseline"])
        tn = sum(r[key] for r in report["ngirit"])
        print(f"total {key}: baseline {tb} -> ngirit {tn} ({(tn-tb)/tb*100:+.1f}%)")
    for mode in report:
        ok = sum(r["test_pass"] for r in report[mode])
        print(f"tes lulus {mode}: {ok}/{len(TASKS)}")
    print(f"catatan: skill sendiri {len(SKILL.split())} kata input, "
          "sekali per sesi, belum dihitung di angka output di atas.")


if __name__ == "__main__":
    main()
