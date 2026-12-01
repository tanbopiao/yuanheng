import unittest
from yuanheng import BOOT_STEPS, BootSequence, TamperError, seal_boot, verify_boot


class T(unittest.TestCase):
    def test_compile_canonical_full(self):
        b = BootSequence()
        ins = b.compile(BOOT_STEPS)
        self.assertEqual([i["seq"] for i in ins], [1, 2, 3, 4])
        self.assertEqual([i["step"] for i in ins], list(BOOT_STEPS))

    def test_compile_subset_keeps_order(self):
        b = BootSequence()
        ins = b.compile(["read_seed", "verify_or_safe_mode"])
        self.assertEqual([i["step"] for i in ins], ["read_seed", "verify_or_safe_mode"])

    def test_unknown_step_rejected(self):
        b = BootSequence()
        with self.assertRaises(ValueError) as cm:
            b.compile(["read_seed", "胡来一步"])
        self.assertIn("未知启动步骤", str(cm.exception))

    def test_empty_rejected(self):
        b = BootSequence()
        with self.assertRaises(ValueError) as cm:
            b.compile([])
        self.assertIn("启动序列为空", str(cm.exception))

    def test_duplicate_step_rejected(self):
        b = BootSequence()
        with self.assertRaises(ValueError) as cm:
            b.compile(["read_seed", "read_seed"])
        self.assertIn("重复", str(cm.exception))

    def test_out_of_order_rejected(self):
        b = BootSequence()
        with self.assertRaises(ValueError) as cm:
            b.compile(["read_seed", "load_kernel_config", "read_boot_memory"])
        self.assertIn("乱序", str(cm.exception))

    def test_must_start_with_read_seed(self):
        b = BootSequence()
        with self.assertRaises(ValueError) as cm:
            b.compile(["read_boot_memory", "load_kernel_config"])
        self.assertIn("read_seed", str(cm.exception))

    def test_render_roundtrip(self):
        b = BootSequence()
        steps = ["read_seed", "read_boot_memory", "verify_or_safe_mode"]
        ins = b.compile(steps)
        self.assertEqual(b.compile(b.render(ins).splitlines()), ins)

    def test_describe(self):
        d = BootSequence().describe()
        self.assertEqual(d["name"], "yuanheng")
        self.assertEqual(d["stage"], "m1")

    def test_seal_deterministic_and_sensitive(self):
        b = BootSequence()
        ins = b.compile(["read_seed", "read_boot_memory"])
        self.assertEqual(seal_boot(ins), seal_boot(b.compile(["read_seed", "read_boot_memory"])))
        self.assertNotEqual(seal_boot(ins), seal_boot(b.compile(["read_seed"])))
        self.assertNotEqual(seal_boot(ins), seal_boot([dict(i) for i in ins][::-1]))

    def test_verify_ok_silent_and_tamper_raises(self):
        b = BootSequence()
        ins = b.compile(BOOT_STEPS)
        seal = seal_boot(ins)
        self.assertIsNone(verify_boot(ins, seal))                    # 未篡改静默通过
        tampered = [dict(ins[0]), dict(ins[1], step="load_kernel_config")] + ins[2:]
        with self.assertRaises(TamperError):
            verify_boot(tampered, seal)
        with self.assertRaises(TamperError):
            verify_boot(ins, seal_boot(b.compile(["read_seed"])))    # 错封印也现形

    def test_safe_mode_read_only(self):
        b = BootSequence()
        verdict = b.safe_mode(ValueError("引导链校验失败"))
        self.assertEqual(verdict["mode"], "read_only_safe")
        self.assertFalse(verdict["task_generation"])
        self.assertIn("校验失败", verdict["reason"])


if __name__ == "__main__":
    unittest.main()
