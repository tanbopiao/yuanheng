# 回归册 · yuanheng

## R1 引导链封印面须覆盖全字段
封印指纹必须覆盖启动步骤的 step 与 seq 全部字段：任何一处增删改（含改步骤、乱序重排、封印后私增步骤）都须验签现形抛 TamperError；错封印（与另一序列的封印比对）同样现形。回归：test_seal_deterministic_and_sensitive、test_verify_ok_silent_and_tamper_raises。

## R2 编译器契约回归
未知步骤、空序列、重复步骤、乱序子序列均须在编译期拒绝并指明原因；启动序列必须以 read_seed 开步（先读本文件，30 秒恢复本体）；render 往返与编译结果一一对应。回归：test_unknown_step_rejected、test_empty_rejected、test_duplicate_step_rejected、test_out_of_order_rejected、test_must_start_with_read_seed、test_render_roundtrip。

## R3 校验失败入只读安全模式
任何校验失败经 safe_mode 处置后必须落只读安全模式：task_generation=False、附失败原因，禁止生成任务（种子第五节第 4 步）。回归：test_safe_mode_read_only。
