#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""fork: release.yml 不再推 itch.io 的自测。

    python3 -B .github/scripts/test_push_to_itch.py     # 全过打 OK,否则非零退出

BestWaveRock fork 没有 itch.io 渠道:发布只走 fork 的 GitHub Release。
push_to_itch.py 脚本文件保留在仓库里(减小每日同步上游时的冲突面),
但 workflow 不得调用它、不得引用 itch 密钥。
"""
from __future__ import annotations

import os
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))


def workflow(name: str) -> str:
    with open(os.path.join(ROOT, ".github", "workflows", name), encoding="utf-8") as f:
        return f.read()


class ForkHasNoItch(unittest.TestCase):
    def test_release_workflow_has_no_itch_step(self):
        text = workflow("release.yml")
        self.assertNotIn("Push to itch.io", text)
        self.assertNotIn("push_to_itch", text)
        self.assertNotIn("ITCH", text)
        self.assertNotIn("butler", text)

    def test_no_workflow_references_itch_secrets(self):
        workflows = os.path.join(ROOT, ".github", "workflows")
        for name in os.listdir(workflows):
            if name.endswith((".yml", ".yaml")):
                self.assertNotIn("secrets.ITCH", workflow(name), name)


if __name__ == "__main__":
    unittest.main(verbosity=2)
