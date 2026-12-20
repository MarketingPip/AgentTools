"""Offline Kimi regression fixture. No npm install or provider credentials."""
import argparse
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import os
import shutil
import subprocess
import tempfile
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
PIN = "ce3af236f12e31906fd55ee35e9baa4ffecf3d0ff7e1e88f100e967518041259"


def stage(root):
    data = (HERE.parents[1] / "kimi-agent-swarm.zip").read_bytes()
    if sha256(data).hexdigest() != PIN:
        raise SystemExit("Unexpected Kimi archive. Review before updating the pin.")
    with ZipFile(BytesIO(data)) as source:
        for name in source.namelist():
            if name == 'package.json' or (
                    name.startswith(('src/', 'test/')) and name.endswith('.js')):
                file = root / name
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_bytes(source.read(name))
    skill = HERE.parents[1] / '.agents/skills/fetch-workbench/scripts/workbench.mjs'
    if skill.is_file():
        shutil.copyfile(skill, root / 'workbench.mjs')
    for module in HERE.glob('*.mjs'):
        shutil.copyfile(module, root / module.name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=['original', 'demo', 'test'], default='demo', nargs='?')
    args = parser.parse_args()
    node = shutil.which('node')
    if not node:
        raise SystemExit("Node 18+ is required")
    commands = {
        'original': ['--test', 'test/agent.test.js', 'test/swarm.test.js'],
        'demo': ['demo.mjs'],
        'test': ['--test', 'integration.test.mjs'],
    }
    env = {k: os.environ[k] for k in ('PATH', 'SYSTEMROOT', 'WINDIR') if k in os.environ}
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        stage(root)
        result = subprocess.run([node, *commands[args.mode]], cwd=root, env=env, timeout=20)
        return result.returncode


if __name__ == '__main__':
    raise SystemExit(main())
