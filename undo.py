import json
import shutil
from pathlib import Path

target = Path(r"整理したいフォルダのパスをここに書く")
log_file = target.parent / "furiwake_log.json"

if not log_file.exists():
    print("記録ファイルがありません。戻せません。")
    raise SystemExit

with open(log_file, encoding="utf-8") as fp:
    records = json.load(fp)

for r in reversed(records):  # 後ろから順に戻す
    src = Path(r["to"])    # 今ある場所
    dst = Path(r["from"])  # 戻したい場所

    if not src.exists():
        print(f"{src.name} が見つからないのでスキップ")
        continue
    if dst.exists():
        print(f"{dst.name} は元の場所に既にあるのでスキップ")
        continue

    shutil.move(str(src), str(dst))
    print(f"{src.name} → {dst.name} に戻しました")

# 空になったフォルダを削除
for d in target.iterdir():
    if d.is_dir() and not any(d.iterdir()):
        try:
            d.rmdir()
        except PermissionError:
            print(f"{d.name} フォルダは削除できませんでした")

log_file.unlink()  # 使い終わった記録を削除
print("Undo完了")