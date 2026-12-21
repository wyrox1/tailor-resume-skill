# Tailor Resume Skill | 中英文简历定制 Skill

[中文](#中文说明) | [English](#english)

一个面向 Codex 的真实、ATS 友好型简历定制 skill。它先确认语言、求职地区、输出格式、候选人资料和目标 JD，再生成内容充实、排版均衡的一页中文或英文简历。

A privacy-conscious Codex skill for creating truthful, ATS-friendly Chinese and English resumes. It confirms the language, target market, output format, candidate source, and target JD before drafting a balanced one-page resume.

## 中文说明

### 核心能力

- 根据已提供的信息确认语言、求职地区、输出格式、资料来源和目标岗位。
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

### 配置 LaTeX 和 PDF 工具

在已安装的 Skill 根目录执行以下命令。脚本先检查现有工具，缺少依赖时才调用系统包管理器。首次安装需要联网，完整 TeX 发行版可能需要数 GB 空间。

**macOS、Debian 和 Ubuntu**

```bash
cd "${CODEX_HOME:-$HOME/.codex}/skills/tailor-resume"
bash scripts/install-deps.sh
```

macOS 使用 [Homebrew](https://brew.sh/) 安装 Python、TeX Live 和 Poppler。已有 MacTeX 时可先将 `/Library/TeX/texbin` 加入 PATH。Debian 和 Ubuntu 使用 apt，普通用户需有 sudo 权限。

**Windows x64**

在 PowerShell 中进入 Skill 根目录，使用 [WinGet](https://learn.microsoft.com/windows/package-manager/winget/) 安装 Python、MiKTeX、Strawberry Perl 和 Poppler。按系统提示确认安装，若新命令暂时不可用，重新打开 PowerShell。

```powershell
.\scripts\install-deps.ps1
python scripts\build.py assets\resume-zh.tex -o outputs\zh.pdf --preview
```

**检查和构建**

```bash
python3 scripts/check-deps.py
bash scripts/build.sh assets/resume-zh.tex -o outputs/zh.pdf --preview
bash scripts/build.sh assets/resume-template.tex -o outputs/en.pdf
```

上面的示例使用占位模板。制作简历时把模板复制到仓库外，改好内容并将源文件路径传给脚本。以源文件所在目录解析相对路径，支持照片和带空格的文件名。仅编译可信的 TeX 源码。

- 检查器会查找命令和宏包，并试编译中英文模板，验证字体、文字提取及逐页渲染。Windows 可用 `python scripts/check-deps.py` 单独检查。
- `--preview` 在 PDF 旁保留逐页 PNG。默认要求一页，可用 `--pages 2` 指定两页。重复传入 `--expect-text` 可核对标题。省略 `-o` 时，PDF 与源文件同名同目录。
- 构建遇到缺字、溢出、页数异常、文字提取或渲染失败时返回非零状态，保留上次成功的 PDF。请查看预览，核对排版和阅读顺序。

其他 Linux 发行版或精简 TeX 环境可按下方[依赖清单](#dependencies)配置。缺包时用当前 TeX 发行版的包管理器补齐，再运行检查器。

### 首次使用

直接提供旧简历、当次补充的信息或指定的外部档案。使用 Obsidian 时，请指定笔记库和笔记路径。Skill 通过已启用的 Obsidian CLI 读取该笔记。将档案、原始照片和生成文件保存在 Skill 目录之外。

```text
用 $tailor-resume 根据这份 JD 定制一页中文 PDF。资料取自我指定的 Obsidian 笔记。
```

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
├── .github/workflows/pdf.yml
├── scripts/
│   ├── install-deps.sh
│   ├── install-deps.ps1
│   ├── check-deps.py
│   ├── build.sh
│   └── build.py
├── agents/
│   └── openai.yaml
├── assets/
│   ├── resume-template.tex
│   └── resume-zh.tex
└── references/
    ├── quantification.md
    └── role-profiles.md
```

### 验证

GitHub Actions 在拉取请求和 main 分支更新时运行。自动测试使用通用占位模板。发布检查包括以下内容。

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

### PDF setup

Run these commands from the installed skill directory. The installers check existing tools first. Initial package downloads require network access and a full TeX installation may take several GB.

**macOS, Debian and Ubuntu**

```bash
cd "${CODEX_HOME:-$HOME/.codex}/skills/tailor-resume"
bash scripts/install-deps.sh
python3 scripts/check-deps.py
bash scripts/build.sh assets/resume-template.tex -o outputs/en.pdf --preview
bash scripts/build.sh assets/resume-zh.tex -o outputs/zh.pdf
```

macOS uses [Homebrew](https://brew.sh/) for Python, TeX Live and Poppler. For MacTeX, make sure `/Library/TeX/texbin` is on PATH. Debian and Ubuntu use apt with sudo when needed.

**Windows x64**

Run PowerShell from the skill root. The installer uses [WinGet](https://learn.microsoft.com/windows/package-manager/winget/) for Python, MiKTeX, Strawberry Perl and Poppler. Follow any prompts and reopen PowerShell if a new command is missing from PATH.

```powershell
.\scripts\install-deps.ps1
python scripts\check-deps.py
python scripts\build.py assets\resume-template.tex -o outputs\en.pdf --preview
```

### Dependencies

| Component | Requirements |
| --- | --- |
| Python | Python 3.9 or newer, standard library only |
| TeX | XeLaTeX, latexmk, Perl and kpsewhich |
| LaTeX packages | article, geometry, fix-cm, fontspec, xeCJK, hyperref, enumitem, titlesec, tabularx, graphicx, xcolor |
| Latin fonts | Times New Roman or TeX Gyre Termes |
| Chinese fonts | Songti SC, SimSun, Noto Serif CJK SC or FandolSong |
| PDF checks | Poppler tools pdfinfo, pdftotext and pdftoppm |

For an existing minimal TeX installation or another Linux distribution, install the missing packages with your current package manager and rerun the checker. The checker compiles both templates to test font selection, text extraction and page rendering.

### Build options

Copy a template to a private work directory and pass your edited source path to the build command. Use trusted TeX sources. Relative assets resolve from the source directory. Omit `-o` to write the PDF beside the source. Use `--preview` to keep numbered PNGs, `--pages 2` for a two-page CV, and repeat `--expect-text` to check required phrases.

The default is one page. Missing characters, overfull boxes, page-count mismatches, failed text extraction and rendering errors fail the build before it replaces a previous PDF. Inspect the preview for spacing and reading order.

### First Use

Supply a resume, information in the conversation, or an external profile. To use Obsidian, specify the vault and note path for the Obsidian CLI. Keep private notes, photos, and generated files outside the skill directory.

```text
Use $tailor-resume to tailor my attached resume to this JD and create a one-page PDF.
```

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
├── .github/workflows/pdf.yml
├── scripts/
│   ├── install-deps.sh
│   ├── install-deps.ps1
│   ├── check-deps.py
│   ├── build.sh
│   └── build.py
├── agents/
│   └── openai.yaml
├── assets/
│   ├── resume-template.tex
│   └── resume-zh.tex
└── references/
    ├── quantification.md
    └── role-profiles.md
```

### Validation

GitHub Actions tests the bundled templates on pull requests and pushes to main. Release checks include the following steps.

- skill frontmatter and directory validation
- sensitive-data, contact-detail, and personal-link scans
- Git whitespace and diff checks
- `latexmk -xelatex` compilation and one-page template verification

## License | 许可

当前仓库尚未授予开源许可；在重新分发或集成到其他项目之前，请先添加明确的许可证。

No license has been granted yet. Add an explicit license before redistributing or incorporating this repository into another project.
