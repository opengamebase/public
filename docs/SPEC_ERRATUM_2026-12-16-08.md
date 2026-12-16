# Specification Erratum — v6.36 (2026-12-16)

| Field | Value |
|---|---|
| Erratum ID | `OGB-SPEC-ERRATUM_2026-12-16-08` |
| Date | 2026-12-16 (Asia/Shanghai) |
| From | `OpenGameBase技术规格书_v6.35_公开版.md` (adopted 2026-12-16) |
| To | `OpenGameBase技术规格书_v6.36_公开版.md` |
| Gap | G-09 option B — §14.3's 「必须实现」 licence-admission snippet names a module, an entry point and a test file that do not exist |
| Status | **ADOPTED — specification text only; no code change in this batch** |
| Contract counts | 41 PG tables, 67 endpoints, 78 error codes, 26 enum types, 7 MCP tools, 166 RV — **all unchanged** |

> This is a **dated, versioned specification erratum**, not a silent edit. It is not legal advice.

## 1. Why the snippet had to change

§14.3 is titled 「关键测试用例清单（节选，**必须实现**）」. Its licence-admission snippet read:

```python
# apps/api/tests/test_license_policy.py
from app.services.license_policy import classify, Admission
...
def test_classify(spdx, expected):
    assert classify(spdx).admission == expected
```

None of that exists. A content search over `apps/` finds no `license_policy` module and no `classify`
or `Admission` name. The real implementation is
`app.core.licensing.policy_v61.evaluate_license(spdx, kind, *, asset_type=None, license_present=True)`,
which returns a `PolicyVerdict` carrying `.admitted`; the real test file is
`tests/unit/test_policy_v61.py`. A reader following the normative list would have failed at the import.

## 2. What changed

**§14.3's snippet** now names the real module, entry point, result attribute and test file, and
carries the `kind` / `asset_type` arguments the real signature requires. A dated note records the
correction.

**`OpenGameBase技术规格书_v6.35_公开版.md`.** Gains a dated historical-version note. The body is
**not rewritten**.

## 3. Verification

Every one of the 14 rows was executed against the real module on 2026-12-16 (read-only), and each
`admitted` value matches the ACCEPT / REJECT the previous snippet asserted. `verify_spec` on v6.36:
P0 0 / P1 0, P2 37, INFO 3, 166 RV.

## 4. What this erratum does not do

- It makes **no migration** and adds no table, column, enum type, enum value, error code, MCP tool,
  permission or RV.
- It changes **no code**. The snippet is a specification example; the test it describes is a
  separate obligation.
- **That obligation is not fully met.** In `tests/unit/test_policy_v61.py` — the file the corrected
  snippet names — seven of the fourteen rows have no assertion: `Apache-2.0`, `CC-BY-4.0`,
  `OGA-BY-3.0`, the `SIL OFL 1.1` alias form, `CC-BY-NC-SA-4.0`, `Commons-Clause` and `UNKNOWN`;
  the empty-string row is exercised through `license_present=False` rather than through an empty
  SPDX id. The corrected snippet makes the list implementable; it does not make it implemented.
- It does not move the version pointers; every validator and document still reads v6.35.
- It does not touch `machine/public-manifest.json` or `machine/registered-gaps.json` (both Tier A).
- It does not create §14.2's negative-sample set `scripts/fixtures/rejects/`, which still does not
  exist (option C, not taken).

## 5. 中文摘要

v6.36 是 **G-09 的规格侧（选项 B）**：§14.3「关键测试用例清单（节选，必须实现）」的许可准入片段此前写
`from app.services.license_policy import classify, Admission`、测试文件
`apps/api/tests/test_license_policy.py`、断言 `classify(spdx).admission`——**该模块与入口都不存在**
（对 `apps/` 内容搜索无 `license_policy` / `classify` / `Admission`）。实际实现是
`app.core.licensing.policy_v61` 的 `evaluate_license(spdx, kind, *, asset_type=None,
license_present=True)`，返回 `PolicyVerdict`（`.admitted`），测试文件是
`tests/unit/test_policy_v61.py`。本版按真实签名改写该片段并加一条带日期注记；**14 行取值已于
2026-12-16 逐行只读实跑核对，全部与原片段断言的 ACCEPT / REJECT 一致**。`verify_spec` 对 v6.36：
P0 0 / P1 0 / P2 37 / INFO 3 / 166 RV。**本勘误不改代码、不做迁移**。**但「必须实现」尚未完全兑现**：
在片段点名的 `tests/unit/test_policy_v61.py` 里，14 行中有 7 行没有断言（`Apache-2.0`、
`CC-BY-4.0`、`OGA-BY-3.0`、`SIL OFL 1.1` 别名形式、`CC-BY-NC-SA-4.0`、`Commons-Clause`、
`UNKNOWN`），空串一行走的是 `license_present=False` 而非空 SPDX id。片段现在**可实现**，但**尚未实现**。
**契约计数不变**：41 表 / 67 端点 / 78 错误码 / 26 枚举类型 / 7 MCP 工具 / 166 RV。v6.35 文件顶部加
历史版本注记，**正文未改写**。**本勘误不移动版本指针**，指针批为下一批。
