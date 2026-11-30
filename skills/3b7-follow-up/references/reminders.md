# 日期与提醒接口

## 已有跟进表

优先映射现有列，保留公司和联系人 ID。新表用这些字段即可。

| 字段 | 用法 |
| --- | --- |
| 公司 ID、联系人 ID、联系轮次或首发 ID | 同名或重跑时定位同一条记录 |
| 首发时间、渠道、回复状态及日期、实际跟进时间及渠道 | 更新计时和行动的依据 |
| 3B、7B、当前下一步、当前行动日期 | 保留原始日期，变更写在当前行动上 |
| 提醒状态及事件 ID | 追踪实际创建、改期或关闭 |
| 最后一次有意义的沟通、下一次回顾日、联系条件或进展 | 选用聊后回顾时，覆盖已约定和适合保持联系的对象 |

## 计算工作日

使用 Python 3.9+ 的标准库。运行以下命令时，工作目录为此 Skill 的目录，也可直接指定实际脚本路径。日期采用 ISO `YYYY-MM-DD`。

```sh
python3 scripts/reminders.py dates 2026-12-21 --holiday 2026-12-25
python3 scripts/reminders.py dates 2026-12-21 --holiday 2026-12-25 --follow-up 2027-01-04
```

返回 `day_3b`、`day_7b`，提供实际跟进日期时另返回 `review_after_follow_up`。可重复添加 `--holiday`。工作周与周一至周五不同时，按用户实际日历计算。原日期用于审计，休假或约定日期的改期应体现在行动表。

## 生成可导入 Outlook Calendar 的文件

先用最新跟进记录筛出仍适用的待办，再填写 `reminders.json`。每条 `key` 在同一轮、同一动作内固定，包括重新安排日期时。用内部 ID 或代号；标题和描述可只放公司代号与动作。时间采用当地 `HH:MM`，时区采用 IANA 名称。用户未指定提醒时刻、且时区已确认时，可采用当地 09:00 并说明。

```json
{
  "time_zone": "America/New_York",
  "time": "09:00",
  "reminders": [
    {"key": "c42:p16:touch1:3B", "date": "2026-12-24", "title": "3B · Northwind · 核对回复", "note": "仍未回复时，考虑同公司的下一位。"}
  ]
}
```

```sh
python3 scripts/reminders.py ics reminders.json follow-ups.ics
```

导出为十分钟、显示空闲的个人日历事件，附开始时提醒，不添加参与者。同一动作的 UID 保持稳定。

在 Outlook 网页版打开 **Calendar → Add calendar → Upload from file**，选择 `.ics` 和目标日历后导入，再核对事件和提醒设置。导入的事件是当时的快照。改期或关闭时，有写权限就更新原事件，否则列明需要调整的旧提醒。 [Microsoft 导入说明](https://support.microsoft.com/en-us/outlook/import-or-subscribe-to-a-calendar-in-outlook-com-or-outlook-on-the-web)
