#!/usr/bin/env python3
"""恒证 CLI —— 自检 + 演示。

self   : 六断言自检（活性三态、台账只增不覆盖、超窗列节点、最新一跳刷新活性）
demo   : 演示 beat → check → 超窗 → stale_nodes 完整流程
"""
import json
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hengzheng import Heartbeat  # noqa: E402


def run_self():
    """六断言自检；断言目标先跑实际终态再落断言。"""
    checks = []

    # ① beat 后 check → alive
    h1 = Heartbeat(now=lambda: 1000)
    h1.beat("NODE-A")
    c1 = h1.check("NODE-A", now=1100)
    checks.append(("beat后判活", c1 == "alive", f"check={c1}（期望 alive）"))

    # ② 超窗 → stale（窗口 72h，超 1 秒即超）
    c2 = h1.check("NODE-A", now=1000 + 72 * 3600 + 1)
    checks.append(("超窗判死", c2 == "stale", f"check={c2}（期望 stale）"))

    # ③ 无记录 → unknown
    c3 = h1.check("从未听过")
    checks.append(("无记录未知", c3 == "unknown", f"check={c3}（期望 unknown）"))

    # ④ 台账只增不覆盖：两跳两行，旧记录原样保留
    fd, path = tempfile.mkstemp(suffix=".jsonl")
    os.close(fd)
    try:
        h4 = Heartbeat(ledger_path=path, now=lambda: 1000)
        h4.beat("NODE-A", note="第一跳")
        h4.beat("NODE-A", note="第二跳")
        lines = [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]
        ok4 = len(lines) == 2 and lines[0]["note"] == "第一跳" and lines[1]["note"] == "第二跳"
        checks.append(("台账只增不覆盖", ok4,
                       f"jsonl行数={len(lines)}，首行note={lines[0]['note']!r}（期望2行且旧记录原样）"))
    finally:
        os.unlink(path)

    # ⑤ stale_nodes 如实列出超窗节点，新鲜节点不误列
    clock = [0]
    h5 = Heartbeat(now=lambda: clock[0])
    h5.beat("快节点")
    clock[0] = 1000 + 72 * 3600
    h5.beat("慢节点")
    out5 = h5.stale_nodes(now=1000 + 72 * 3600 + 5)
    checks.append(("超窗列节点", out5 == ["快节点"], f"stale_nodes={out5}（期望 ['快节点']）"))

    # ⑥ 最新一跳刷新活性：旧跳超窗但新跳在窗口内 → alive
    clock6 = [0]
    h6 = Heartbeat(now=lambda: clock6[0])
    h6.beat("NODE-A")          # t=0 第一跳
    clock6[0] = 10
    h6.beat("NODE-A")          # t=10 第二跳
    c6 = h6.check("NODE-A", max_age_seconds=5, now=12)
    checks.append(("最新一跳刷新", c6 == "alive", f"check={c6}（期望 alive）"))

    failed = [c for c in checks if not c[1]]
    for name, ok, detail in checks:
        print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}")
    print(f"self: {len(checks) - len(failed)}/{len(checks)} passed")
    return 0 if not failed else 1


def run_demo():
    """演示 beat → check → 超窗 → stale_nodes。"""
    clock = [0]
    h = Heartbeat(now=lambda: clock[0])
    print("== 恒证 · 心跳持续验证 演示 ==")
    print(f"describe: {h.describe()}")

    h.beat("网关节点", note="首发心跳")
    h.beat("计算节点", note="首发心跳")
    print(f"t=0 两节点各跳一跳 → check: 网关={h.check('网关节点')} 计算={h.check('计算节点')}")

    clock[0] = 10 * 3600
    h.beat("网关节点", note="十小时后例行心跳")
    print(f"t=10h 网关补跳 → check: 网关={h.check('网关节点')} 计算={h.check('计算节点')}")

    clock[0] = 72 * 3600 + 60
    print(f"t=72h+1min → check: 网关={h.check('网关节点')} 计算={h.check('计算节点')}")
    print(f"stale_nodes: {h.stale_nodes()}")
    print("== 演示结束：台账只增不覆盖，超窗节点如实现形 ==")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "self"
    if cmd == "self":
        sys.exit(run_self())
    elif cmd == "demo":
        run_demo()
    else:
        print(__doc__)
        sys.exit(2)
