# 人工文件回传检查表

## Gold 阶段

- [ ] G1 与 G2 是两位不同的人。
- [ ] G1 返回 Study A 和 Study B 两个 JSON。
- [ ] G2 返回 Study A 和 Study B 两个 JSON。
- [ ] 四个 JSON 均为页面原始导出，未手工修改。
- [ ] 同一角色在两个文件中使用相同 pseudonym，G1/G2 pseudonym 不同。
- [ ] 不把 G1/G2 文件相互转发。

## 资格阶段

- [ ] 仅在 Stage206 成功后分发 19 个资格 ZIP。
- [ ] A1-A6、C1、F1-F5、R1-R7 共 19 个不同的人。
- [ ] 每人只收到自己的 `<ROLE>_qualification.zip`。
- [ ] 收齐 19 个 `<ROLE>_qualification.json`。
- [ ] 未补考、未按分数换角色、未公布逐题 gold。

## 正式初始标注

- [ ] 仅在 Stage207 确认 19 人全部通过后分发。
- [ ] A1-A6 每人返回一个完整正式 JSON。
- [ ] F1-F4 每人返回一个完整正式 JSON。
- [ ] R1-R6 每人返回一个完整正式 JSON。
- [ ] C1、F5、R7 未收到初始标注包。
- [ ] 没有人查看模型、方法、自动标签、blind map 或其他人的标签。

## 仲裁与最终分析

- [ ] 初始文件先冻结，再生成真实分歧包。
- [ ] C1、F5、R7 只处理各自面板的分歧。
- [ ] 仲裁前未删除案例、调 prompt 或按结果重跑模型。
- [ ] 报告 raw agreement、AC1/kappa、adjudicated counts 和 confusion matrix。
- [ ] LLM judge 与人工 gold 的比较不被描述为人工替代。
- [ ] Study B 自动与人工差异按冻结 5 pp gate 处理。
