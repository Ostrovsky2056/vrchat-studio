# VRChat Studio

可开源审阅版 v0.1.0。把 VRChat 数字商品从选品推进到可验证交付。支持衣服、发型、小物、场景和纯 3D 素材。建模软件可替换；已有合法模型可跳过建模。可使用 Unity 批处理，不强制安装 MCP。

## 支持的平台

v0.1 只支持 BOOTH 商品发布与版本更新流程；其他市场尚未实现。

## 使用
把 vrchat-studio 文件夹复制到当前项目的 .agents/skills/，或复制到自己的 Codex skills 目录。尚未安装到任何全局环境。示例：
> 用 vrchat-studio 做一个支持 PC VRChat 的合照道具。目标是生成 Blender 或等效源文件、Unity 测试包和日文商品页草稿，不发布。

命令：python vrchat-studio/scripts/release_gate.py <外部工作目录中的 release.json>
测试：python -m unittest discover -s vrchat-studio/tests -v

自动检查只在本地校验记录、文件和哈希，不连接账号、不安装软件、不上传。样例测试使用虚构资产，不代表已在 VRChat、Unity 或 BOOTH 跑通此 Skill。没有附带商城商品、付费头像、SDK、截图、账号或第三方素材。独立编写，采用 [MIT License](LICENSE)。本项目与 BOOTH、VRChat 无官方关联。

Unity 预检：python vrchat-studio/scripts/doctor.py <Unity 项目目录>。仅报告工程结构、编辑器版本和声明的 SDK，不宣称实际安装实例可用。如使用已有合法模型，不需要安装 Blender。

