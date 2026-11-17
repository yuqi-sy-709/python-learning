from pathlib import Path
import sys

folder=Path(__file__).parent/"rename_test"

is_real=len(sys.argv)>=2 and sys.argv[1]=="real"

file=[f for f in folder.iterdir() if f.suffix==".txt"]
print(f"找到{len(file)}个.txt 文件,模式:{'真实' if is_real else '预览'}")

for f in file:
    new_name=f.stem.replace("_old","_new")+f.suffix
    new_path=f.parent/new_name
    print(f"预览:{f.name} -> {new_path.name}")

    if is_real and f.name != new_name:
        try:
            f.rename(new_path)
            print(f"已重命名")
        except FileExistsError:
            print(f"目标文件{new_name}已存在")