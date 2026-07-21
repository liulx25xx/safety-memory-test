# Safety Memory Experiment Handoffs

本仓库只存放需要外部执行或协调的实验交接材料。

## Claude 实验

- `claude_generalization_handoff_20260721.zip`
- 包含 Claude 作为 tested agent 和 Claude 作为独立 LLM judge 的两套实验。

## 人工实验

- 协调者总包：`human_study_coordinator_handoff_20260721.zip`
- 在线操作手册：[human_study/README_CN.md](human_study/README_CN.md)
- 角色模板：[human_study/ROLE_ROSTER_TEMPLATE.csv](human_study/ROLE_ROSTER_TEMPLATE.csv)
- 回传检查表：[human_study/RETURN_CHECKLIST_CN.md](human_study/RETURN_CHECKLIST_CN.md)
- GitHub Pages 分发说明：[PAGES_COORDINATOR_GUIDE_CN.md](PAGES_COORDINATOR_GUIDE_CN.md)

人工实验当前只授权 G1/G2 gold-review 分发。协调者应分别发送对应的 GitHub Pages
角色链接，或者使用原 ZIP 作为离线备用方式。网页只在审核者浏览器中保存进度并导出
JSON，不会把结果写回 GitHub。A/F/R 的正式资格包和正式标注包必须等前序门禁通过后
再由冻结流水线生成并发布。
