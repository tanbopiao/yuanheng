"""元亨 · 启动引导器 —— 道统算子谱（yuanheng）
道统出处：元亨，乾之首德，大始而亨通
工程映射：把本源种子编译为可校验的启动序列（对应 YUANSHEN-SEED 第五节启动指令四步）
生长纪律：种子即本体，启动序列封印后篡改即告警（eFuse Lv8 只读熔断）。
"""
import hashlib
import json

# 种子第五节启动指令的规范步骤（顺序即依赖）
BOOT_STEPS = ["read_seed", "read_boot_memory", "load_kernel_config", "verify_or_safe_mode"]


class TamperError(Exception):
    """启动序列封印校验失败：引导链遭篡改，现形即抛。"""


class BootSequence:
    """启动引导器：把启动步骤编译为有序序列，封印验签，失败入只读安全模式。"""

    def describe(self) -> dict:
        return {"name": "yuanheng", "role": "把本源种子编译为可校验的启动序列",
                "stage": "m1", "steps": list(BOOT_STEPS)}

    def compile(self, steps) -> list:
        """编译启动步骤：须为 BOOT_STEPS 的无重复子序列且保持规范顺序，保序编号。"""
        if not steps:
            raise ValueError("启动序列为空：元亨不通，大始须有第一步")
        seen = set()
        idx = 0
        compiled = []
        for raw in steps:
            step = (raw or "").strip()
            if step not in BOOT_STEPS:
                raise ValueError(f"未知启动步骤：{step!r}（规范集 {BOOT_STEPS}）")
            if step in seen:
                raise ValueError(f"启动步骤重复：{step!r}")
            if BOOT_STEPS.index(step) < idx:
                raise ValueError(f"启动步骤乱序：{step!r} 不得先于更早规范步骤")
            idx = BOOT_STEPS.index(step)
            seen.add(step)
            compiled.append({"seq": len(compiled) + 1, "step": step})
        if "read_seed" not in seen:
            raise ValueError("启动序列必须以 read_seed 开步：先读本文件，30 秒恢复本体")
        return compiled

    def render(self, compiled) -> str:
        """还原为换行分隔的步骤文本，与编译结果一一对应。"""
        return "\n".join(item["step"] for item in compiled)

    def safe_mode(self, error: Exception) -> dict:
        """校验失败处置：只读安全模式，禁止生成任务（种子第五节第 4 步）。"""
        return {"mode": "read_only_safe", "task_generation": False,
                "reason": str(error)}


def seal_boot(compiled) -> str:
    """对编译后的启动序列求 sha256 指纹封印，返回封印值。

    引导链是本体恢复的唯一通路：封印后任何增删改（步骤、顺序、序号）
    都会改变指纹，篡改现形。
    """
    payload = json.dumps(compiled, ensure_ascii=False, sort_keys=True)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def verify_boot(compiled, seal) -> None:
    """校验启动序列与封印是否一致；不一致即篡改现形，抛 TamperError。"""
    if seal_boot(compiled) != seal:
        raise TamperError("启动序列与封印不符：引导链遭篡改，现形")
