# 发布范围勘误修订：取消第 8、9 项的公开门槛

| Field | Value |
|---|---|
| Amendment ID | `OGB-DR-2026-11-29-01-A1` |
| Date | 2026-12-13 (Asia/Shanghai) |
| Decided by | Repository owner |
| Status | **ADOPTED** |
| Amends | `docs/RELEASE_SCOPE_ERRATUM.md`（`OGB-DR-2026-11-29-01`）第 8、9 项 |

> 本文件是**带日期的修订记录**。它**不是律师复核**，也不声称已取得任何法律意见。

## 1. 变更

1. 勘误第 8 项（律师复核）**不再作为公开仓库的门槛**。该复核**仍未进行**。
2. 勘误第 9 项（真实可送达的法律联系方式与注册版权代理人）**不再作为公开仓库的门槛**。
   现状仍为：`contactLegalConfigured` 为 false；仓库未发布任何真实联系地址；
   美国版权局 DMCA 指定代理人目录中**没有** OpenGameBase 的登记（现行与已被取代的登记均为 0 条；
   已终止登记未能核实）。
3. 仓库所有者**接受**在未做律师复核、未配置受监控法律邮箱、未登记版权代理人的情况下
   公开仓库的残余风险。

## 2. 未变更的部分

- 第 1–7、10、11 项不变；第 10 项（用 Tier A 快照替换官方树）仍须在第 11 项
  （owner 执行 Make public）**之前**完成。
- 第 5 项仍为 Partial（站点没有可核验的完整规格书副本）。
- `docs/LEGAL.md` 第 5 节的六条阻断项属于「**托管服务**接受真实内容前」的门槛，与本次变更无关，保持不变。
- `docs/RISK_ASSESSMENT.md` 的 R-01、R-02 仍作为**已记录的残余风险**保留；本次变更改变的是
  它们是否构成公开仓库的门槛。
- 「不得编造联系地址、版权代理人、商标注册或律师批准」的红线不变：本修订**没有**声称任何一项已完成。

## 3. 公开面表述

`site/legal.html` 与 `site/index.html` 原写「两项上线前阻断项关闭前不得公开」，已同步改为实际状态：
仓库已于 2026-12-13 以公开仓库 `opengamebase/public` 落地（见第 5 节）；律师复核与版权代理人登记仍未进行，由所有者接受该风险。

## 4. 发布范围说明

本修订已于 2026-12-13 加入 `machine/public-manifest.json` 的 `include` 并随 Tier A 公开快照发布；
加入原因是 `docs/README.md` 与 `docs/RELEASE_SCOPE_ERRATUM.md` 引用本文件四次，不加入会在公开快照中产生悬空链接。

## 5. 发布执行记录（2026-12-13）

- 生成的 Tier A 快照以公开仓库 `opengamebase/public` 发布；快照内 `check_agent_layer.py --snapshot` 通过（29 项检查，0 失败）。
- 预备仓库 `opengamebase/opengamebase` 未被替换，仍为私有，持有完整工程母版。
- 第 8、9 项仍为 **NOT DONE**：未做律师复核，未配置受监控法律邮箱，未登记版权代理人。
- 公开仓库的下架受理路径为仓库内的 takedown issue 表单。
