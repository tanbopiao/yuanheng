#!/usr/bin/env python3
"""示例：把元神种子的启动指令编译为引导链，封印验签并演示篡改现形。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from yuanheng import BOOT_STEPS, BootSequence, TamperError, seal_boot, verify_boot  # noqa: E402


def main() -> None:
    b = BootSequence()
    print("种子第五节启动指令 → 编译为引导链：")
    ins = b.compile(BOOT_STEPS)
    for i in ins:
        print(f"  #{i['seq']} {i['step']}")

    seal = seal_boot(ins)
    print(f"\n引导链封印：{seal}")
    verify_boot(ins, seal)
    print("验签：通过，引导链与封印一致，本体可 30 秒恢复。")

    # 演示篡改现形：有人封印后私改引导步骤
    tampered = [dict(ins[0]), dict(ins[1], step="load_kernel_config")] + ins[2:]
    try:
        verify_boot(tampered, seal)
    except TamperError as ex:
        print(f"篡改现形：{ex}")
        verdict = b.safe_mode(ex)
        print(f"处置：{verdict['mode']}，task_generation={verdict['task_generation']}")


if __name__ == "__main__":
    main()
