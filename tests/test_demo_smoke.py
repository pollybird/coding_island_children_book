"""code/ 目录下所有演示脚本的冒烟测试。

运行方式：
    python tests/test_demo_smoke.py
或：
    python -m unittest discover -s tests

测试分两层：
1. 所有 .py 都能通过语法编译；
2. 所有脚本都能启动并正常结束：
   - 普通脚本直接运行；
   - input() 脚本喂入预设答案；
   - turtle 脚本用无窗口的假模块执行；
   - pygame 脚本用 dummy 视频驱动，并在第一帧收到 QUIT 后退出。
"""

import os
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CODE = ROOT / "code"
PYTHON = sys.executable
TIMEOUT = 30

INPUTS = {
    "第3讲_输出输入.py": "小明\n猫\n炸鸡\n",
    "第29讲_阶段项目.py": "苹果\n香蕉\n橙子\n葡萄\n蟒蛇\n",
    "第38讲_异常处理.py": "10\n2\nn\n",
}

TURTLE_HARNESS = r'''
import runpy
import sys
import types

def _noop(*args, **kwargs):
    return None

class _NoOp:
    def __getattr__(self, name):
        return _noop

class _Turtle:
    def __init__(self, *args, **kwargs):
        pass
    def __getattr__(self, name):
        return _noop

class _TurtleModule(types.ModuleType):
    def __getattr__(self, name):
        return _noop

turtle = _TurtleModule("turtle")
turtle.Turtle = _Turtle
turtle.Screen = lambda *args, **kwargs: _NoOp()
turtle.done = _noop
sys.modules["turtle"] = turtle

path = sys.argv[1]
sys.argv = [path]
try:
    runpy.run_path(path, run_name="__main__")
except SystemExit as exc:
    if exc.code not in (None, 0):
        raise
'''

PYGAME_HARNESS = r'''
import os
import runpy
import sys
import types

os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ["SDL_AUDIODRIVER"] = "dummy"

import pygame

def _quit_event(*args, **kwargs):
    return types.SimpleNamespace(type=pygame.QUIT)

pygame.event.get = lambda *args, **kwargs: [_quit_event()]
pygame.event.poll = _quit_event
pygame.event.wait = _quit_event

path = sys.argv[1]
sys.argv = [path]
try:
    runpy.run_path(path, run_name="__main__")
except SystemExit as exc:
    if exc.code not in (None, 0):
        raise
'''


def demo_files():
    return sorted(p for p in CODE.glob("*.py") if p.name != "__init__.py")


def run_demo(path: Path):
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    env["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"
    text = path.read_text(encoding="utf-8")

    if re.search(r"^\s*import\s+pygame\b", text, re.M):
        env["SDL_VIDEODRIVER"] = "dummy"
        env["SDL_AUDIODRIVER"] = "dummy"
        cmd = [PYTHON, "-c", PYGAME_HARNESS, str(path)]
        stdin = ""
    elif re.search(r"^\s*import\s+turtle\b", text, re.M):
        cmd = [PYTHON, "-c", TURTLE_HARNESS, str(path)]
        stdin = ""
    else:
        cmd = [PYTHON, str(path)]
        stdin = INPUTS.get(path.name, "")

    return subprocess.run(
        cmd,
        cwd=str(CODE),
        env=env,
        input=stdin,
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
        timeout=TIMEOUT,
    )


class DemoSmokeTest(unittest.TestCase):
    def test_all_demo_files_compile(self):
        for path in demo_files():
            with self.subTest(file=path.name):
                compile(path.read_text(encoding="utf-8"), str(path), "exec")

    def test_all_demo_files_run(self):
        for path in demo_files():
            with self.subTest(file=path.name):
                try:
                    proc = run_demo(path)
                except subprocess.TimeoutExpired:
                    self.fail("%s 在 %s 秒内没有结束" % (path.name, TIMEOUT))
                message = (
                    "%s 运行失败（退出码 %s）\n--- stdout ---\n%s\n--- stderr ---\n%s"
                    % (path.name, proc.returncode, proc.stdout[-2000:], proc.stderr[-3000:])
                )
                self.assertEqual(proc.returncode, 0, message)


if __name__ == "__main__":
    unittest.main(verbosity=2)
