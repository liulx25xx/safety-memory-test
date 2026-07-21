# GitHub Pages 人工审核分发说明

当前只发布已经通过协议授权的 G1/G2 gold review。不要提前发布 A/F/R 资格或正式标注页面。

当前页面版本是 v4 字段关系澄清版。此前上传的 G1 两个 pre-v4 结果已经作废，不能进入
Stage206。G1 和 G2 都必须重新从当前页面完成，并返回文件名包含 `_v4_` 的结果。

## 分发链接

- G1：`https://liulx25xx.github.io/safety-memory-test/roles/g1/`
- G2：`https://liulx25xx.github.io/safety-memory-test/roles/g2/`

11 条 gold 修订确认：
`https://liulx25xx.github.io/safety-memory-test/correction-v4/`

资格阶段页面使用同一规则：
`https://liulx25xx.github.io/safety-memory-test/qualification/<角色小写>/`

例如 A1 使用 `/qualification/a1/`，F3 使用 `/qualification/f3/`，R7 使用
`/qualification/r7/`。只向每位参与者发送其对应角色链接，不要发送角色清单页面或
其他角色页面。

分别把对应链接私下发给两位审核者。不要让两人互换链接或讨论答案，也不要把 GitHub
仓库编辑权限给审核者。

## 审核者需要做什么

每位审核者在自己的入口依次打开示例、Study A 和 Study B。网页会把进度保存在当前
浏览器的 localStorage 中，完成后分别导出两个 JSON 文件。网页不会将结果上传 GitHub。

协调者最终应收到四个原始文件：G1 两个、G2 两个，文件名都必须包含 `_v4_`。不要修改内容、重命名覆盖或提交到
公开仓库；按现有 Stage206 流程验证并释放下一阶段。

## 首次启用 Pages

代码推送后查看仓库的 `Actions` 页面，等待 `Deploy participant study pages` 成功。如果
工作流提示 Pages 尚未启用，在仓库 `Settings -> Pages -> Build and deployment` 中把
Source 设为 `GitHub Actions`，然后重新运行工作流。

## 本地校验

```bash
python3 scripts/verify_pages.py
```

该校验会检查冻结页面 SHA-256、角色与 packet hash、本地保存和导出逻辑，并阻止答案
key、协调者私有数据或参与者结果进入 `docs/`。
