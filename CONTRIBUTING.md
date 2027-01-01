# 贡献指南

感谢你参与 student-grade-cli 项目的开发。为了保证代码质量和协作效率，请在提交代码前阅读本指南。

## 一、Issue 提交要求

如果发现程序错误或希望增加新功能，请先创建 Issue。提交 Issue 时应说明：

1. 问题标题；
2. 运行环境，包括 Python 版本和操作系统；
3. 复现步骤；
4. 预期结果；
5. 实际结果；
6. 相关截图或错误信息。

在开始修改前，建议先在 Issue 中说明修改方案，避免实现方向与项目需求不一致。

## 二、分支与提交要求

1. 点击仓库右上角的 Fork 按钮，将项目复制到自己的账号下。
2. 从 main 分支创建新的功能分支，例如 `feature/add-student-query`。
3. 修改代码后，使用以下命令提交：

```bash
git add .
git commit -m "feat: add student query command"
