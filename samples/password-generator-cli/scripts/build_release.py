from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PyInstaller.archive.readers import CArchiveReader


def _run(cmd: list[str], *, cwd: Path) -> None:
    print(">>>", " ".join(cmd))
    subprocess.run(cmd, check=True, cwd=cwd)


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        description="PyInstaller onefileビルドと配布用ZIP作成を行います。",
    )
    parser.add_argument(
        "--app-name",
        default="PasswordGeneratorCLI",
        help="アプリ名（既定: PasswordGeneratorCLI）",
    )
    parser.add_argument(
        "--exe-name",
        default="passgen.exe",
        help="生成する実行ファイル名（既定: passgen.exe）",
    )
    parser.add_argument(
        "--skip-build",
        action="store_true",
        help="dist にある既存の Windows onefile EXE を使用する",
    )
    parser.add_argument(
        "--clean",
        action="store_true",
        help="出力先が存在する場合に削除して作り直す",
    )
    args = parser.parse_args(argv)

    repo_root = Path(__file__).resolve().parents[1]
    entry = repo_root / "password_gen.py"
    dist_root = repo_root / "dist"
    output_root = repo_root / "release"
    release_dir = output_root / args.app_name
    if Path(args.app_name).name != args.app_name or args.app_name.rstrip(
        " ."
    ).casefold() in ("", "licenses", "readme.txt"):
        parser.error("--app-name にはフォルダ名を指定してください")
    if (
        Path(args.exe_name).name != args.exe_name
        or Path(args.exe_name).suffix.lower() != ".exe"
    ):
        parser.error("--exe-name には .exe で終わるファイル名を指定してください")
    if release_dir.exists() and not args.clean:
        raise SystemExit(f"[ERROR] 出力先が既に存在します: {release_dir}")

    exe = dist_root / args.exe_name
    if not args.skip_build:
        if sys.platform != "win32":
            parser.error("Windows 配布用の EXE は Windows 上でビルドしてください")
        _run(
            [
                sys.executable,
                "-m",
                "PyInstaller",
                "--onefile",
                "--console",
                "--noconfirm",
                "--clean",
                "--name",
                exe.stem,
                "--distpath",
                str(dist_root),
                str(entry),
            ],
            cwd=repo_root,
        )

    if not exe.is_file():
        raise SystemExit(f"[ERROR] EXE がありません: {exe}")
    with exe.open("rb") as source:
        if source.read(2) != b"MZ":
            raise SystemExit(f"[ERROR] Windows EXE ではありません: {exe}")
    archive = CArchiveReader(str(exe))
    if not any(
        name.lower().startswith("python") and name.lower().endswith(".dll")
        for name in archive.toc
    ):
        raise SystemExit(f"[ERROR] Python DLL を内包した onefile EXE が必要です: {exe}")

    zip_path = output_root / f"{args.app_name}.zip"
    with tempfile.TemporaryDirectory(dir=output_root) as staging:
        package = Path(staging) / args.app_name
        app_dir = package / "app"
        app_dir.mkdir(parents=True)
        shutil.copy2(exe, app_dir / exe.name)
        shutil.copy2(output_root / "README.txt", package)
        shutil.copy2(repo_root.parents[1] / "LICENSE", package)
        shutil.copytree(output_root / "LICENSES", package / "LICENSES")
        new_zip = shutil.make_archive(str(package), "zip", staging, args.app_name)
        if release_dir.exists():
            shutil.rmtree(release_dir)
        package.rename(release_dir)
        Path(new_zip).replace(zip_path)
    print(f"[OK] ZIP作成: {zip_path}")
    print(f"[OK] リリース出力: {release_dir}")


if __name__ == "__main__":
    main()
