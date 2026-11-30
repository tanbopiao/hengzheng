#!/usr/bin/env python3
"""恒证示例：beat → check → 超窗 → stale_nodes 完整流程。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from hengzheng import Heartbeat  # noqa: E402


def main():
    clock = [0]
    h = Heartbeat(now=lambda: clock[0])

    print("== 恒证 · 心跳持续验证 示例 ==")
    h.beat("节点甲", note="首发心跳")
    h.beat("节点乙", note="首发心跳")
    print(f"t=0 两节点各跳一跳 → 甲={h.check('节点甲')} 乙={h.check('节点乙')}")

    clock[0] = 72 * 3600 + 1
    print(f"t=72h+1s（超窗1秒）→ 甲={h.check('节点甲')} 乙={h.check('节点乙')}")
    print(f"超窗节点清单: {h.stale_nodes()}")

    clock[0] = 72 * 3600 + 2
    h.beat("节点甲", note="补跳刷新")
    print(f"甲补跳后 → 甲={h.check('节点甲')}，乙仍在超窗清单: {h.stale_nodes()}")
    print("== 台账只增不覆盖：任何一跳都不会改写旧记录 ==")


if __name__ == "__main__":
    main()
