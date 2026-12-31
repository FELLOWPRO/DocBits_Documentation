---
description: '让公差和采购订单参考方向明确'
---

# 让公差和采购订单参考方向明确

2 percent 的公差不是固定金额。它是您所比较那一侧的 2 percent，因此同一条发票行在一个方向上不通过，在另一个方向上却可能通过。本页用一组数值展示这一点，给出三个可复现的练习，然后列出六种比较方向以及您可以复制到自己测试中的卡片参数。

请在 Advanced Test 中、在您自己的测试组织里，针对一张带有已匹配采购订单的合成文档完成这些练习。

## 参考侧就是基准

在经检查的 PO 卡片 version 5 中，`document_po` 把文档值与采购订单值比较，因此 PO 值是百分比公差的基准。`po_document` 同时反转比较方向和基准。六种允许的方向还包括收货侧。请显式设置方向、运算符和 Any/All，而不要相信保存的卡片中残留的设置。

## 练习 1：相同数值，两个方向

**目标：** 看到同样的数字得出两个不同的结果。

1. 设置一张已匹配的 PO 为 `100`，文档单位价格为 `102.02`。
2. 用运算符 `eq` 和 `2` percent 的容差比较，先用 `document_po`。预期 `false`：100 的 2 percent 是 2，因此含端点的区间是 98 到 102，而 102.02 高出区间 0.02。
3. 用 `po_document` 重复同一用例。预期 `true`：102.02 的 2 percent 是 2.0404，因此区间是 99.9796 到 104.0604，PO 值 100 位于其中。

**完成标准：** 两个结果和两个区间都已写下，并且您能说出每个方向上百分比是根据哪个值计算的。

绝对容差 `2` 的行为不同：它使用被比较值的单位，不随基准移动。

## 练习 2：找到确切的边界

**目标：** 了解区间边缘是否算在内。

1. 保持 `document_po`、`eq` 和 2 percent 的容差，把文档值改为 `102`。
2. 运行该用例，然后用 `102.01` 再运行一次。

**完成标准：** `102` 返回 `true`，`102.01` 返回 `false`。边界是含端点的：102 恰好位于区间 98 到 102 的上边界上。

## 练习 3：Any、All 以及被比较的行

**目标：** 了解卡片如何处理多行，以及没有可比较内容时会发生什么。

1. 针对同一张已匹配的 PO 构建一张包含两行的文档：一行在公差内，一行在公差外。
2. 先用 `match_any` 运行该卡片，再用 `match_all` 运行。
3. 运行一张完全没有可比较行的文档。

**完成标准：** `match_any` 在那一条匹配的行上通过，`match_all` 在任意一次比较失败时就失败，而无可比较行的文档返回数据错误。在 version 5 中这是错误，而不是被自动满足的 All。

## 哪一侧是基准？

| 存储的选项 | 被比较侧 | 参考侧（百分比基准） |
| --- | --- | --- |
| `po_document` | 采购订单 | 文档 |
| `received_document` | 收货数据 | 文档 |
| `po_received` | 采购订单 | 收货数据 |
| `document_po` | 文档 | 采购订单 |
| `document_received` | 文档 | 收货数据 |
| `received_po` | 收货数据 | 采购订单 |

## 在信任现有工作流之前检查

该卡片按计价单位归一化价格，并根据方向使用 PO 或收货数据，因此请先检查匹配、数量和单位。Any 需要一个匹配的比较；All 需要实际进行的每一次比较都匹配。请单独跟踪未匹配的行。

对现有工作流，请重新读取保存的 version、方向和运算符：迁移更改过比较设置，因此历史标签不足以作为验收证据。记录数值和参考、确切边界、最小超出量、舍入精度、缺失的 PO 以及未匹配的行。这项计算不能替代用您自己的 PO 主数据进行的验收。

## 卡片和示例参数

这些值描述单个卡片参数，而不是可导入的完整工作流。请把 YOUR\_\* 替换为您自己的测试选择。设计器管理隐藏的调用方 ID。目录：Dev，DocFlow 2.10.38，21 October 2026；请在您自己的组织中检查可用的版本和授权。

### `condition_docfield_operator_docfield_tolerances` · v2

标识：`d0472648-d1a2-499d-83e3-b47306ae130a`

| 参数 | 类型 / 可选值 | 示例 |
| --- | --- | --- |
| `field_name_left` | `field_name_left:str` | `"total_amount"` |
| `operator` | `eq / neq / gt / ge / lt / le` | `"eq"` |
| `field_name_right` | `field_name_right:str` | `"expected_amount"` |
| `tolerance_amount` | `tolerance_amount` | `"2"` |
| `tolerance_type` | `percent / value` | `"percent"` |

### `condition_doc_to_po_unit_price` · v5

标识：`ed2cd0fe-ac87-4bae-9a86-0b0576159b28`

| 参数 | 类型 / 可选值 | 示例 |
| --- | --- | --- |
| `operator_any_all` | `match_any / match_all` | `"match_all"` |
| `operator` | `eq / neq / gt / ge / lt / le` | `"eq"` |
| `tolerance_amount` | `tolerance_amount` | `"2"` |
| `tolerance_type` | `percent / value` | `"percent"` |
| `comparison_data` | `po_document / received_document / po_received / document_po / document_received / received_po` | `"document_po"` |

## 业务测试用例

| 用例 | 输入 / 设置 | 预期结果 |
| --- | --- | --- |
| PO-01 | document\_po；PO=100；DOC=102；eq；2 percent | true |
| PO-02 | document\_po；PO=100；DOC=102.02；eq；2 percent | false |
| PO-03 | po\_document；PO=100；DOC=102.02；eq；2 percent | true |
| PO-04 | compared\_rows=0 | 数据错误 |
| PO-05 | unmatched\_rows>0 | 单独检查覆盖情况 |

## 证据与限制

参数和行为已对照 Dev 目录和经检查的源代码修订版本核实。业务测试用例是验收程序。本章未执行个人审批、真实数据变更和交付。

[继续学习](./) · [培训套件](workflow-training-kit.md)
