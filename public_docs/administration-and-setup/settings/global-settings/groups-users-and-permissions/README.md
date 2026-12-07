# Groups, Users and Permissions

These three areas answer three different questions: **who** can sign in (Users), **which company unit** they work in (Sub-Organizations), and **what** they may do and see (Groups and Permissions). All three are found under **Settings → Organization & Access**.

| If you need to… | Open… |
| --- | --- |
| Add or edit a person's account, give or take away administrator rights | **Settings → Organization & Access → Users**; read [Users](users/README.md). |
| Separate people and documents by company unit | **Settings → Organization & Access → Sub-Organizations**; read [Sub-Organizations](sub-organizations/README.md). |
| Control what a team may see and do, per document type and field | **Settings → Organization & Access → Groups and Permissions**; read [Groups and Permissions](groups-and-permissions/README.md). |

## Video: create a group and test document access

With group permissions already enabled, the video creates an isolated reviewer group and adds a non-admin test user. The group may list, view and edit assigned invoices; deletion, bulk changes and approvals stay unavailable. After saving and reopening the settings, the ordinary user sees the assigned invoice and does not see an unassigned control document.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/groups-permissions-admin/v1/en.mp4" %}

[Watch with subtitles](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/groups-permissions-admin/v1/en.html)

## If a user cannot see a document or action

Check the user's account and organization first. Then check the user's group permissions: see [Access Control](groups-and-permissions/access-control.md) and [Troubleshooting](groups-and-permissions/troubleshooting.md). Use a non-admin test account to confirm the access a normal user will actually have before you change a live organization, because administrators are never restricted by group permissions. Switching the whole permission system on or off is described in [Activating Permissions](groups-and-permissions/activating-permissions.md).
