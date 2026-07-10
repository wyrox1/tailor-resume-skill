# Security Policy | 安全政策

## 中文

### 支持范围

安全修复仅针对默认分支 `main` 的最新版本。使用旧提交或修改版时，请先确认问题是否仍能在 `main` 复现。

### 报告安全问题

请使用 GitHub 的[私密漏洞报告](https://github.com/wyrox1/tailor-resume-skill/security/advisories/new)。不要在公开 Issue 中披露漏洞细节、访问令牌、候选人资料、旧简历、照片或生成的简历文件。

报告中请包含：

- 受影响的文件或流程
- 可复现步骤
- 潜在影响
- 建议修复方式（如有）

### 候选人数据安全

- 将个人资料保存在 `references/candidate-profile.local.md`；该文件已被 Git 忽略。
- 不要提交真实姓名、电话、邮箱、住址、工作授权、证件照、旧简历或生成结果。
- 不要把访问令牌、API Key、公司内部信息或受保密协议约束的内容写入 profile、JD 或项目描述。
- 若个人信息或凭据被误提交，请立即撤销相关凭据，并在公开前从 Git 历史中清除数据。

## English

### Supported Version

Security fixes target the latest version on the default `main` branch. Confirm that an issue still reproduces on `main` before reporting problems found in older or modified copies.

### Reporting a Vulnerability

Use GitHub [private vulnerability reporting](https://github.com/wyrox1/tailor-resume-skill/security/advisories/new). Do not disclose vulnerability details, access tokens, candidate profiles, source resumes, portraits, or generated resume files in a public issue.

Include:

- the affected file or workflow
- reproduction steps
- potential impact
- a suggested remediation, when available

### Candidate Data Safety

- Store personal data in `references/candidate-profile.local.md`; Git ignores this file.
- Never commit real names, phone numbers, email addresses, home addresses, work authorization, portraits, source resumes, or generated outputs.
- Never place access tokens, API keys, internal company information, or NDA-protected content in a profile, JD, or project description.
- If personal data or credentials are committed accidentally, revoke affected credentials immediately and remove the data from Git history before public disclosure.
