# My Codex Skills

个人 Codex 技能集合，包括 16 个可直接调用的技能和 1 个共享组件 [nature-shared](nature-shared/)。科研技能面向自动驾驶、智能交通、具身智能、机器人与 AI 研究。

## 技能目录

| 目录 | 技能名称 | 用途 |
| --- | --- | --- |
| [anti-defensive-writing](anti-defensive-writing/SKILL.md) | anti-defensive-writing | 学术叙事与表达优化，减少防御性写作 |
| [citation-management](citation-management/SKILL.md) | citation-management | 文献检索、引文核验、BibTeX 和参考文献格式管理 |
| [clean-user-facing-text](clean-user-facing-text/SKILL.md) | clean-user-facing-text | 润色中英文文本，在本地检查不可见字符和写作风格，按需检查文件元数据 |
| [codex-sci-ppt](codex-sci-ppt/SKILL.md) | codex-sci-ppt | 绘制科研示意图或重绘参考图，生成图形和文字可编辑的 PowerPoint 文件 |
| [lieflat-less-ai-tone](lieflat-less-ai-tone/SKILL.md) | lieflat-less-ai-tone | 检测中文成稿中的 AI 写作痕迹，确认修改范围后改写并复测 |
| [literature-review](literature-review/SKILL.md) | literature-review | 系统性文献检索、筛选、评价与综述 |
| [nature-figure](nature-figure/SKILL.md) | nature-figure | 科研数据图、图形摘要与图件检查 |
| [nature-image2ppt](nature-image2ppt/SKILL.md) | nature-image2ppt | 将已有图片、扫描件或图片型幻灯片还原为可编辑 PPT |
| [nature-paper2ppt](nature-paper2ppt/SKILL.md) | nature-paper2ppt | 根据论文和阅读笔记制作学术汇报 |
| [nature-polishing](nature-polishing/SKILL.md) | nature-polishing | 学术润色、翻译、压缩及 LaTeX 排版 |
| [nature-proposal-writer](nature-proposal-writer/SKILL.md) | researchwrite | 研究计划、开题报告与项目申请书 |
| [nature-response](nature-response/SKILL.md) | nature-response | 逐点回复审稿意见、返修信与修订稿一致性检查 |
| [nature-statistics](nature-statistics/SKILL.md) | nature-statistics | 统计报告、实验单位与不确定性检查 |
| [patent-drafting](patent-drafting/SKILL.md) | patent-drafting | 中文专利交底、权利要求、说明书与审查修改 |
| [peer-review](peer-review/SKILL.md) | peer-review | 局部核查、技术审稿与按需独立多人评审 |
| [scientific-writing](scientific-writing/SKILL.md) | scientific-writing | 中英文论文起草、论证重构、LaTeX 与首次投稿材料 |

写作和审稿共用[实验依据检查](nature-shared/core/research-evidence.md)。论文起草可选中文、英文或中译英。技术审稿默认给出一份报告，独立多人评审需明确提出。参考文献工具默认离线检查，添加 `--check-dois` 后比对 Crossref 可用字段。完整核验还要对照出版来源和实际引用内容。

## 依赖与来源

更新旧安装时，先确认新目录完整并保留个人修改，再移除旧的 `nature-writing`、`nature-reviewer` 和 `nature-ref-verifier`。对应能力现分别由 `scientific-writing`、`peer-review` 和 `citation-management` 提供。上游来源及许可见 [Nature Skills 说明](NOTICE-nature-skills.md)。

保留 `nature-shared` 以及 `anti-defensive-writing`，供科研写作等流程按需读取。综述技能复用 `citation-management` 的文献检索及 DOI 元数据工具。文献脚本依赖 Python 3.10 或更高版本，可在选用的环境中运行 `python -m pip install -r citation-management/requirements.txt`。

[Clean User-Facing Text](clean-user-facing-text/) 基于 [Watermarks Remover](https://github.com/guillaumemeyer/watermarks-remover/tree/8320bad225839afca084be0673464ff345dc3f3a/skills/clean-user-facing-text) 的本地定制版，附[原项目 MIT 许可证](clean-user-facing-text/LICENSE)。文本检查可在本地运行，文件元数据检查与清理需另行部署[服务](clean-user-facing-text/references/service-api.md)。

[Codex Sci-PPT](https://github.com/yulinpeng2023-create/codex-sci-ppt/tree/599394eb745c8eae7c10d64fc1792fe3fe7e8fea) 采用 [MIT 许可](codex-sci-ppt/LICENSE)，附[第三方声明](codex-sci-ppt/THIRD_PARTY_NOTICES.md)。建议使用 Python 3.11，并在独立环境中运行 `python -m pip install -r codex-sci-ppt/requirements.txt`。

[Lieflat Less AI Tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone/tree/fe77df00a27cf94428632ad449a4aecdcb83db41) 由 shiujan 创作，按 [CC BY-NC 4.0](lieflat-less-ai-tone/LICENSE) 许可原样收录，仅限非商业使用。

## 安装

将需要的技能目录复制到个人技能目录。本机使用的目录为 Windows 下的 `%USERPROFILE%\.codex\skills`，其他平台可使用 `~/.codex/skills`。

例如，使用 PowerShell 安装科学写作技能及其共享资料。

```powershell
git clone https://github.com/SafeDL/mycodexskills.git
$destination = Join-Path $env:USERPROFILE '.codex\skills'
New-Item -ItemType Directory -Path $destination -Force | Out-Null
foreach ($name in 'scientific-writing', 'nature-shared', 'anti-defensive-writing') {
    Copy-Item -LiteralPath (Join-Path '.\mycodexskills' $name) -Destination $destination -Recurse -Force
}
```

每个技能以自身的 `SKILL.md` 为入口；运行依赖和使用方式见对应技能文档。保留完整目录，以便脚本、参考资料和资源之间的相对路径正常工作。

## 同步范围

本仓库收录个人独立技能，不包含 Codex 的 `.system` 系统技能、插件缓存或账户凭据。各技能原有的许可证、作者信息及说明保留在对应目录中。
