# My Codex Skills

个人 Codex 技能集合，包含 19 个可直接调用的技能和 1 个共享组件。使用 Nature 系列技能时，请同时保留 [nature-shared](nature-shared/) 目录。

下表列出部分技能。

| 目录 | 技能名称 | 用途 |
| --- | --- | --- |
| [anti-defensive-writing](anti-defensive-writing/SKILL.md) | anti-defensive-writing | 学术叙事与表达优化，减少防御性写作 |
| [citation-management](citation-management/SKILL.md) | citation-management | 文献检索、引文核验、BibTeX 和参考文献格式管理 |
| [clean-user-facing-text](clean-user-facing-text/SKILL.md) | clean-user-facing-text | 润色中英文文本，在本地检查不可见字符和写作风格，按需检查文件元数据 |
| [codex-sci-ppt](codex-sci-ppt/SKILL.md) | codex-sci-ppt | 绘制科研示意图或重绘参考图，生成图形和文字可编辑的 PowerPoint 文件 |
| [lieflat-less-ai-tone](lieflat-less-ai-tone/SKILL.md) | lieflat-less-ai-tone | 检测中文成稿中的 AI 写作痕迹，确认修改范围后改写并复测 |
| [literature-review](literature-review/SKILL.md) | literature-review | 系统性文献检索、筛选、评价与综述 |
| [patent-drafting](patent-drafting/SKILL.md) | patent-drafting | 中文专利交底、权利要求、说明书与审查修改 |
| [peer-review](peer-review/SKILL.md) | peer-review | 科研论文评审、实验设计检查与审稿回复支持 |
| [scientific-writing](scientific-writing/SKILL.md) | scientific-writing | 中英文科研论文写作、修改及 LaTeX 内容组织 |

科研类技能主要面向自动驾驶、智能交通、机器人与 AI 相关研究。

[Clean User-Facing Text](clean-user-facing-text/) 基于 [Watermarks Remover](https://github.com/guillaumemeyer/watermarks-remover/tree/8320bad225839afca084be0673464ff345dc3f3a/skills/clean-user-facing-text) 的本地定制版，附[原项目 MIT 许可证](clean-user-facing-text/LICENSE)。文本检查可在本地运行，文件元数据检查与清理需另行部署[服务](clean-user-facing-text/references/service-api.md)。

[Codex Sci-PPT](https://github.com/yulinpeng2023-create/codex-sci-ppt/tree/599394eb745c8eae7c10d64fc1792fe3fe7e8fea) 采用 [MIT 许可](codex-sci-ppt/LICENSE)，附[第三方声明](codex-sci-ppt/THIRD_PARTY_NOTICES.md)。建议使用 Python 3.11，并在独立环境中运行 `python -m pip install -r codex-sci-ppt/requirements.txt`。

[Lieflat Less AI Tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone/tree/fe77df00a27cf94428632ad449a4aecdcb83db41) 由 shiujan 创作，按 [CC BY-NC 4.0](lieflat-less-ai-tone/LICENSE) 许可原样收录，仅限非商业使用。

## 安装

将需要的技能目录复制到个人技能目录。本机使用的目录为 Windows 下的 `%USERPROFILE%\.codex\skills`，其他平台可使用 `~/.codex/skills`。

例如，在 PowerShell 中安装科学写作技能：

```powershell
git clone https://github.com/SafeDL/mycodexskills.git
$destination = Join-Path $env:USERPROFILE '.codex\skills'
New-Item -ItemType Directory -Path $destination -Force | Out-Null
Copy-Item -LiteralPath '.\mycodexskills\scientific-writing' -Destination $destination -Recurse -Force
```

每个技能以自身的 `SKILL.md` 为入口；运行依赖和使用方式见对应技能文档。保留完整目录，以便脚本、参考资料和资源之间的相对路径正常工作。

## 同步范围

本仓库收录个人独立技能，不包含 Codex 的 `.system` 系统技能、插件缓存或账户凭据。各技能原有的许可证、作者信息及说明保留在对应目录中。
