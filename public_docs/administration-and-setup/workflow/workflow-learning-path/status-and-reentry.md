---
description: >-
  使用 Change Status to 卡片，避免状态更改再次启动同一个 Workflow。
---

# 更改状态而不重新启动 Workflow

当文档获得新状态时，DocBits 会启动适用于该状态的 Workflow。其中可能包括刚刚更改状态的那个 Workflow。如果它的条件仍然匹配，它会再次运行，并创建第二个任务或第二次导出。

本页介绍如何设置 Workflow，使每个文档只经过它一次。

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/zh.mp4" %}

**视频:** Change status 卡与循环防护 · 0:44 · [字幕 (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/zh.vtt)

<details>

<summary>文字稿</summary>

**Change status** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/zh.mp4#t=0.25)

Change status 卡将文档设为新状态，例如 Rejected。

**Trigger workflows** · [0:10](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/zh.mp4#t=10.083)

Trigger workflows 决定后续。开启后，若新状态会启动 Workflow（如 Ready for validation），Workflow 会为此文档重新运行。

**关闭：不会循环** · [0:23](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/zh.mp4#t=23.05)

Workflow 若设置会再启动自身的状态，就可能循环。状态更改不应启动 Workflow 时，请关闭 Trigger workflows。

**示例：拒绝，不再重新启动** · [0:35](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/zh.mp4#t=35.416)

例如：检查失败，此卡将状态设为 Rejected，并关闭 Trigger workflows，因此不会重新启动。

</details>

## 关键设置

[Change Status to](../cards-overview/then/status/change-status-to.md) 卡片用于设置新状态。它的 **Trigger Workflows** 设置决定此次状态更改是否可以启动 Workflow：

* **false:** 不启动任何 Workflow。除非另一个 Workflow 需要继续处理该文档，否则请使用此值。
* **true:** DocBits 会启动条件与文档新状态匹配的 Workflow。其中可能包括执行此更改的 Workflow 本身。

卡片页面介绍了所有状态和卡片版本。

## 状态更改后会启动哪些 Workflow

当 **Trigger Workflows** 设为 **true** 时，DocBits 会检查每个已启用的 Workflow，并核对其中关于文档类型和状态的条件，例如 **Document status** 卡片。如果文档在新状态下符合条件，该 Workflow 就会启动。

不检查状态的 Workflow 与**所有**状态都匹配。因此，当它自己更改状态时，新状态会再次启动它。

将文档更改为它已有的状态不会产生任何效果：状态保持不变，也不会启动任何 Workflow。

## 示例：运行一次与运行两次

规则：Workflow 完成工作后，它自己的条件必须不再匹配。

<figure><img src="../../../.gitbook/assets/status-change-runs-once-vs-twice-zh.png" alt="两个 Workflow，Trigger Workflows 都设为 true。左侧：条件检查 Type is Invoice 且状态为 Ready for validation。更改为 Pending Approval 后，条件不再匹配，Workflow 不会再次启动，结果为 1 个任务。右侧：条件只检查 Type is Invoice。新状态会第二次启动该 Workflow，它创建第二个任务，并再次设置 Pending Approval，但这不会改变任何内容。结果为 2 个任务。" width="800"><figcaption><p>同一个 Workflow，有状态条件和没有状态条件的对比</p></figcaption></figure>

在右侧，Workflow 第二次运行，并创建了一个重复任务。它之所以在此停止，只是因为第二次状态更改设置的是文档已有的状态。

**两个 Workflow 可能互相启动。** 如果一个 Workflow 设置 **Pending Approval**，另一个 Workflow 又把文档设回 **Ready for validation**，并且两者都使用 **true**，它们就会不断互相启动。请为每个 Workflow 添加关于其起始状态的条件，并且只在需要时使用 **true**。

## 逐步设置

1. **使用 Change Status to 的版本 3。** 旧版本没有 **Trigger Workflows** 设置（请参阅[卡片版本](../cards-overview/then/status/change-status-to.md)）。
2. **检查起始状态。** 添加 **And** 卡片 **Document status**（位于 **And → Status** 下），并将其设为 **Is** **Ready for validation**。请参阅[单个 Document status 条件](../cards-overview/and/status/single-document-status-condition.md)。如果仅凭状态无法判断这一步是否已完成，还应检查 Workflow 完成时会填写的某个字段。
3. **添加操作**，例如创建任务或导出文档。
4. **添加 Change Status to**，并选择下一个状态，例如 **Pending Approval**。
5. **选择 Trigger Workflows 的值。** 先使用 **false**。只有当另一个 Workflow 需要在新状态下继续处理时，才选择 **true**。
6. **用真实文档试一试。** 确认只创建了一个任务或一次导出，并且文档已具有新状态。

{% hint style="info" %}
Workflow 设计器中的测试只模拟状态更改。状态不会被保存，也不会启动其他 Workflow。要查看实际效果，请使用真实文档。
{% endhint %}

## 内置保护

当 Workflow 一次又一次地互相启动时，DocBits 会限制由此造成的影响：

* **每个文档同一时间只运行一个 Workflow。** 针对同一文档的运行会互相等待，每次运行看到的都是上一次运行结束时的文档状态。
* **运行次数上限。** 默认情况下，同一个 Workflow 在一个文档上最多运行 50 次。之后，DocBits 不再为该文档启动它。

这些限制最终会停止重复，但在此之前可能已经产生了许多任务或导出。真正能防止重复的是状态条件。如果重复会造成实际问题，还应在执行操作前检查是否重复，例如该文档是否已有未完成的任务。

## 相关内容

* [Change Status to](../cards-overview/then/status/change-status-to.md)：卡片、其状态和版本
* [单个 Document status 条件](../cards-overview/and/status/single-document-status-condition.md)：在条件中检查文档状态
* [我的工作流何时运行？](workflow-execution-model.md)
* [学习路径概览](./)
