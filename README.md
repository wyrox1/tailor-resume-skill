# Tailor Resume Skill | 中英文简历定制 Skill

[中文](#中文说明) | [English](#english)

一个面向 Codex 的真实、ATS 友好型简历定制 skill。它先确认语言、求职地区、输出格式、候选人资料和目标 JD，再生成内容充实、排版均衡的一页中文或英文简历。

A privacy-conscious Codex skill for creating truthful, ATS-friendly Chinese and English resumes. It confirms the language, target market, output format, candidate source, and target JD before drafting a balanced one-page resume.

## 中文说明

### 核心能力

- 首次使用时集中确认中文/英文、求职地区、Word/PDF、资料来源和目标 JD。
- 根据 JD 选择和重排教育、经历、项目、技能与语言。
- 使用成果导向 bullet，优先呈现效率、质量、延迟、吞吐、缺陷、周期和自动化指标。
- 支持中文、英文、中英各一份，以及 Word、PDF、Word + PDF 或 Markdown 草稿。
- 默认生成一页简历，并通过渲染检查调整字体、行距、边距和内容密度。
- 中文支持宋体风格及可选商务蓝标题；英文 ATS 版本默认全黑。

### 安装

```bash
git clone https://github.com/wyrox1/tailor-resume-skill.git "${CODEX_HOME:-$HOME/.codex}/skills/tailor-resume"
```

重新启动 Codex，或开始一个新任务，使 skill 被重新发现。

### 首次使用

公开仓库中的 `references/candidate-profile.md` 只是空白模板。请创建本地资料文件：

```bash
cp references/candidate-profile.md references/candidate-profile.local.md
```

填写 `candidate-profile.local.md`，或在首次调用时上传旧简历。该本地文件已被 `.gitignore` 排除，不应提交到公开仓库。

调用示例：

```text
Use $tailor-resume to tailor my resume for this JD.
```

skill 会先询问尚未确认的信息，不会重复追问用户已经说明的内容。

### 隐私原则

- 仓库不包含候选人姓名、联系方式、真实经历、论文编号、个人项目链接或照片。
- 不要提交填写后的个人 profile、证件照、旧简历或生成结果。
- 个人 GitHub/作品集链接只应写在对应项目下，不应默认放在页眉。
- 不得编造雇主、学历、技术能力、工作授权或无法解释的成果指标。

### 文件结构

```text
tailor-resume-skill/
├── SKILL.md
├── README.md
├── SECURITY.md
├── agents/
│   └── openai.yaml
├── assets/
│   └── resume-template.tex
└── references/
    ├── candidate-profile.md
    └── role-profiles.md
```

### 验证

发布前执行了以下检查：

- skill frontmatter 与目录结构校验
- 敏感信息、联系方式和个人链接扫描
- Git diff 空白与格式检查
- `latexmk -xelatex` 模板编译和单页输出检查

## English

### Features

- Confirms language, target market, Word/PDF format, candidate source, and target JD in one intake step.
- Selects and reorders education, experience, projects, skills, and languages for the JD.
- Uses outcome-oriented bullets focused on efficiency, quality, latency, throughput, defects, cycle time, and automation.
- Supports Chinese, English, separate bilingual versions, Word, PDF, Word + PDF, and Markdown drafts.
- Targets one balanced page and verifies rendered output before delivery.
- Uses Songti-style Chinese typography with optional business-blue headings; English ATS resumes remain black by default.

### Installation

```bash
git clone https://github.com/wyrox1/tailor-resume-skill.git "${CODEX_HOME:-$HOME/.codex}/skills/tailor-resume"
```

Restart Codex or begin a new task so the skill can be rediscovered.

### First Use

`references/candidate-profile.md` is an empty public template. Create a local profile before adding personal data:

```bash
cp references/candidate-profile.md references/candidate-profile.local.md
```

Populate `candidate-profile.local.md`, or upload an existing resume during onboarding. The local profile is excluded by `.gitignore` and must not be committed to the public repository.

Example invocation:

```text
Use $tailor-resume to tailor my resume for this JD.
```

The skill asks only for missing information and does not repeat questions the user has already answered.

### Privacy Model

- The repository contains no candidate names, contact details, real employment history, publication identifiers, personal project URLs, or photos.
- Never commit a populated candidate profile, portrait, source resume, or generated resume output.
- Put portfolio links beside the corresponding project rather than in the header by default.
- Never invent employers, education, skills, work authorization, or metrics the candidate cannot defend.

### Repository Structure

```text
tailor-resume-skill/
├── SKILL.md
├── README.md
├── SECURITY.md
├── agents/
│   └── openai.yaml
├── assets/
│   └── resume-template.tex
└── references/
    ├── candidate-profile.md
    └── role-profiles.md
```

### Validation

The public package is checked with:

- skill frontmatter and directory validation
- sensitive-data, contact-detail, and personal-link scans
- Git whitespace and diff checks
- `latexmk -xelatex` compilation and one-page template verification

## License | 许可

当前仓库尚未授予开源许可；在重新分发或集成到其他项目之前，请先添加明确的许可证。

No license has been granted yet. Add an explicit license before redistributing or incorporating this repository into another project.
