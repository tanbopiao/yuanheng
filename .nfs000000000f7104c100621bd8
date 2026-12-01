#!/usr/bin/env python3
"""元亨 CLI —— 启动序列编译、封印、验签一条龙。

用法：
    python3 yuanheng_cli.py self   # 六项自检断言
    python3 yuanheng_cli.py demo   # 演示：种子编译为启动序列并封印验签
"""
import sys

from yuanheng import BOOT_STEPS, BootSequence, TamperError, seal_boot, verify_boot


def demo() -> None:
    b = BootSequence()
    ins = b.compile(BOOT_STEPS)
    print("== 启动序列 ==")
    for i in ins:
        print(f"  #{i['seq']} {i['step']}")
    seal = seal_boot(ins)
    print(f"== 引导链封印 == {seal[:16]}…")
    verify_boot(ins, seal)
    print("== 验签 == 通过，引导链与封印一致")


def self_test() -> None:
    b = BootSequence()
    # 1. 描述：定名与角色
    d = b.describe()
    assert d["name"] == "yuanheng" and d["stage"] == "m1", d
    # 2. 编译：规范全序列保序编号
    ins = b.compile(BOOT_STEPS)
    assert [i["seq"] for i in ins] == [1, 2, 3, 4], ins
    # 3. 渲染往返一致
    assert b.compile(b.render(ins).splitlines()) == ins
    # 4. 未知步骤拒绝
    try:
        b.compile(["read_seed", "胡来一步"])
        raise AssertionError("未知步骤未被拒绝")
    except ValueError as ex:
        assert "未知启动步骤" in str(ex), ex
    # 5. 乱序拒绝（read_boot_memory 不得后置到 load_kernel_config 之后）
    try:
        b.compile(["read_seed", "load_kernel_config", "read_boot_memory"])
        raise AssertionError("乱序未被拒绝")
    except ValueError as ex:
        assert "乱序" in str(ex), ex
    # 6. 封印验签：未篡改静默、篡改现形
    seal = seal_boot(ins)
    assert verify_boot(ins, seal) is None
    try:
        verify_boot([dict(i) for i in ins][:-1] + [dict(ins[-1], step="read_seed")], seal)
        raise AssertionError("篡改未现形")
    except TamperError:
        pass
    print("self: 6/6 assertions passed")


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "demo"
    if mode == "self":
        self_test()
    else:
        demo()
