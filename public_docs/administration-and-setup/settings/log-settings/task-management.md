# Task Management

**Task Management** lists the scheduled background tasks that DocBits runs automatically, for example recurring imports, clean-ups and synchronizations. For each task you see when it last ran, how often it runs and when it runs next. You can also start a task immediately. Use the page when you need to check that a recurring job is running on schedule, or to run it again outside its normal schedule.

The page is available to administrators at `/settings/log-settings`. It is not listed in the Settings menu, so open it by that address, or from a link provided by DocBits support.

<figure><img src="../../../.gitbook/assets/task_management_overview.png" alt="Task Management Overview"><figcaption></figcaption></figure>

## The task list

| Column | Meaning |
| --- | --- |
| **Task** | The name of the background task. |
| **Ran for the last time** | Date and time of the most recent run, shown in your configured date format. |
| **Interval** | How often the task runs, for example every day at a fixed time. |
| **Run next time** | When the task is scheduled to run next. |
| **Start now** | The refresh button runs the task again right away. |

* **Search**: type in the **Search Task** field to find a task by name.
* **Sort**: use the small arrows next to a column heading to sort the list.
* **Rearrange**: drag a column heading to move the column.
* **Paging**: choose **Tasks per Page** (10, 15, 20 or 25) at the bottom and use the page controls to move through the list.

## Starting a task manually

Select the refresh button in the **Start now** column. DocBits confirms with the message that the task has been retriggered, or with an error message if it could not be started. The regular schedule is not changed.

{% hint style="warning" %}
A task started by hand runs for your whole organization, in addition to its normal schedule. Only start a task if you know what it does, and do not start the same task repeatedly while it is still running. If you are unsure which task to run, ask DocBits support first.
{% endhint %}

**Related guides** · [Activity Logging](README.md)
