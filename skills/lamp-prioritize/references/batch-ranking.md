# 批量排序接口

将选中的雇主行映射到 UTF-8 JSON 数组，最少提供 `company` 和三个评分字段。评分未知时可用 `null` 或省略键。先根据实际源表确认评分口径，比如旧表可能用 `Alumni` 作表头。保留行对应关系和用户已有的证据字段。

```json
[
  {"company_id":"northwind","company":"Northwind","motivation":3,"posting":2,"advocacy":"Y"},
  {"company_id":"cedar","company":"Cedar","motivation":3,"posting":null,"advocacy":"N"}
]
```

从此 Skill 的目录运行，或为脚本指定实际路径。Python 3.9+，仅标准库。

```sh
python3 scripts/rank_lamp.py employers.json
```

可用标准输入传入 JSON。输出 JSON 数组，每项有 `rank`、`pending_fields` 和完整的原始 `employer` 对象。输入中的分数应为 JSON 整数，Advocacy 为大写 `Y` 或 `N`。若用户要求只更新部分范围，按稳定的公司 ID 或当前源行映射写回，确保整行的字段一致。该工具只计算排名。
