# 用户组、用户和权限

这三个区域回答三个不同的问题：**谁**可以登录（用户）、他们在**哪个公司单位**工作（子组织），以及他们可以执行和查看**什么**（用户组和权限）。三者都位于 **设置 → 组织与访问权限** 下。

| 如果你需要…… | 打开…… |
| --- | --- |
| 添加或编辑某人的账户，授予或收回管理员权限 | **设置 → 组织与访问权限 → 用户**；然后阅读[用户](users/README.md)。 |
| 按公司单位区分人员和文档 | **设置 → 组织与访问权限 → 子组织**；然后阅读[子组织](sub-organizations/README.md)。 |
| 按文档类型和字段控制团队可以查看和执行的操作 | **设置 → 组织与访问权限 → 组和权限**；然后阅读[用户组和权限](groups-and-permissions/README.md)。 |

## 视频：创建用户组并测试文档访问权限

在用户组权限已启用的环境中，视频创建了审核用户组并添加了无管理员权限的测试用户。该用户组可以列出、查看和编辑分配给它的发票；删除、批量修改和审批保持不可用。保存并重新打开设置后，普通用户可以看到已分配的发票，看不到未分配的对照文档。

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/groups-permissions-admin/v1/zh.mp4" %}

[观看带字幕的视频](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/groups-permissions-admin/v1/zh.html)

## 如果用户看不到某份文档或某项操作

请先检查用户的账户和所属组织，然后检查用户所属用户组的权限：参见[访问控制](groups-and-permissions/access-control.md)和[故障排查](groups-and-permissions/troubleshooting.md)。在更改正式组织的设置前，请使用非管理员测试账户确认普通用户实际拥有的访问权限，因为管理员从不受用户组权限的限制。整个权限系统的开启与关闭，参见[激活权限](groups-and-permissions/activating-permissions.md)。
