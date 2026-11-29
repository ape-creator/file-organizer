from pathlib import Path
import shutil
import json

target = Path(r"整理したいフォルダのパスをここに書く")
log_file = target.parent / "furiwake_log.json"


def unique_path(dest_dir, name):
    path = dest_dir / name
    if not path.exists():
        return path
    stem = path.stem
    suffix = path.suffix
    n = 1
    while True:
        new_path = dest_dir / f"{stem}_{n}{suffix}"
        if not new_path.exists():
            return new_path
        n += 1


records = []  # 移動の記録

for f in target.iterdir():
    if f.is_file():
        ext = f.suffix.lower().lstrip(".") or "その他"
        dest = target / ext
        dest.mkdir(exist_ok=True)

        new_path = unique_path(dest, f.name)
        shutil.move(str(f), str(new_path))

        records.append({"from": str(f), "to": str(new_path)})
        print(f"{f.name} → {ext}/{new_path.name}")

with open(log_file, "w", encoding="utf-8") as fp:
    json.dump(records, fp, ensure_ascii=False, indent=2)
print(f"{len(records)}件の記録を保存しました")