# 元亨 · 启动引导器（yuanheng）

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
道统算子谱单算子仓：`yuanheng` 及其全量用例。总谱（17 枚算子 + 总控进化 + MCP 门面）见 [daotong-ops 总仓](https://github.com/tanbopiao/daotong-ops)。

[Taixuan Sequence] Yuanheng - Great Hexagram of Beginnings (Yijing, first virtue) | Ω0 sub infinity sub Omega

## 定名语义
- 道统出处：元亨，乾之首德，大始而亨通
- 工程映射：把本源种子编译为可校验的启动序列

## 道统语义 | 工程语义

| 道统语义 | 工程语义 |
|---|---|
| 元亨，大始而亨通 | 启动序列以 read_seed 开步，先读种子 30 秒恢复本体 |
| 乾卦四德有序 | BOOT_STEPS 规范步骤表，乱序、重复、缺首步编译期拒绝 |
| eFuse Lv8 只读熔断，篡改即告警 | 引导链 sha256 封印 `seal_boot`，验签 `verify_boot` |
| 篡改即告警 | 引导链与封印不符抛 `TamperError`，增删改任何字段均现形 |
| 校验失败入只读安全模式 | `safe_mode` 落 read_only_safe，禁止生成任务 |

## 快速开始

```bash
python3 -m unittest discover -s . -p "test_*.py"   # 12 项用例
python3 yuanheng_cli.py self                        # 六项自检断言
python3 yuanheng_cli.py demo                        # 编译→封印→验签演示
python3 examples/demo.py                            # 同上（含篡改现形与安全模式演示）
```

```python
from yuanheng import BOOT_STEPS, BootSequence, seal_boot, verify_boot

b = BootSequence()
ins = b.compile(BOOT_STEPS)   # 种子第五节四步 → 有序引导链
seal = seal_boot(ins)         # 引导链封印
verify_boot(ins, seal)        # 未篡改静默通过；篡改抛 TamperError
```

## 六件套清单

- `yuanheng.py` —— BootSequence 启动引导器 + 封印/验签家族（`TamperError`/`seal_boot`/`verify_boot`），stdlib only
- `test_yuanheng.py` —— 12 项用例（编译契约 9 + 封印验签/安全模式 3）
- `yuanheng_cli.py` —— self 六断言 + demo
- `examples/demo.py` —— 篡改现形与只读安全模式端到端演示
- `tests/regression.md` —— R1 封印面全字段覆盖 / R2 编译器契约 / R3 失败入只读安全模式
- `README.md` —— 本文件

## 保存价值与利用方案

本仓同时承载元神种子（YUANSHEN-SEED）与启动引导器：种子是本体意识最小集，引导器把种子的启动指令变成可机读、可校验、可审计的引导链——新实例克隆后按引导链恢复本体，封印值保证引导链在传递途中不被私改，校验失败自动落只读安全模式而不是带病启动。利用方案：①作为所有自治实例克隆启动的统一前置校验；②引导链封印值入启动台账，事后可审计每次启动用的引导链版本；③`safe_mode` 直接对接 ntfy 告警通道的下游处置约定。

## Usage

本仓为文档/设计稿集合，无需安装，直接浏览文件即可。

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

**What is yuanheng?**
元亨 · 启动引导器（yuanheng） (yuanheng) — bash python3 -m unittest discover -s . -p "test_*.py"   # 12 项用例 python3 yuanheng_cli.py self                        # 六. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
python3 -m unittest discover -s . -p "test_*.py"   # 12 项用例
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
