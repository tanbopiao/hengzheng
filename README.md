# 恒证 · 心跳持续验证（hengzheng）

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
道统算子谱单算子仓：`hengzheng` 及其全量用例。总谱（17 枚算子 + 总控进化 + MCP 门面）见 [daotong-ops 总仓](https://github.com/tanbopiao/daotong-ops)。

## 定名语义与工程映射

| 道统语义 | 工程语义 |
| --- | --- |
| 恒久之证 | 节点心跳与持续活性证明 |
| 一跳一证 | beat 追加一跳，台账只增不覆盖 |
| 三态现形 | check 判 alive / stale / unknown，错态与断链在此现形 |
| 过者如列 | stale_nodes 如实列出超窗节点，不误报不遗漏 |

- 道统出处：恒久之证
- 工程映射：节点心跳与持续活性证明

## 快速开始

```bash
# 全量测试（6 测）
python3 -m unittest discover -s . -p "test_*.py"

# CLI 自检（六断言）
python3 hengzheng_cli.py self

# 流程演示
python3 hengzheng_cli.py demo
python3 examples/demo.py
```

## 六件套

| 件 | 文件 | 说明 |
| --- | --- | --- |
| 核心 | `hengzheng.py` | Heartbeat：beat 采集心跳、check 判活性、stale_nodes 列超窗节点 |
| 测试 | `test_hengzheng.py` | 6 测：三态边界、台账只增、超窗列节点、最新一跳刷新 |
| CLI | `hengzheng_cli.py` | self 六断言自检 + demo 流程演示 |
| 示例 | `examples/demo.py` | beat → check → 超窗 → stale_nodes 路径自举演示 |
| 回归锚 | `tests/regression.md` | R1 台账只增不覆盖 / R2 三态不混淆 / R3 超窗如实列出 |
| 文档 | `README.md` | 定名语义、工程映射、快速开始 |

## 保存价值与利用方案

心跳台账与体系班次调度同谱：每小时进化班次、A2A 心跳、元神自治进化，都靠「持续活性证明」说话——节点是否还活着，不看承诺看台账。利用方案：体系内各班次与常驻服务统一接入恒证式心跳，台账只增不覆盖，事后可审计任一时刻任一节点的活性；超窗节点如实现形，治理决议据此发令。

生长纪律：本地生长自由，推送远端需治理决议发令。

MIT Licensed

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is hengzheng?**
恒证 · 心跳持续验证（hengzheng） (hengzheng) — bash. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.
