# VRChat Studio

**把 VRChat 衣服、发型、小物和场景，从设计稿做成买家能安装、能验证的商品。**

[English overview](#english-overview) · [快速开始](#快速开始) · [验证范围](#验证范围) · [MIT License](LICENSE)

**当前版本：v0.1.2 · 支持的商品平台：BOOTH**

VRChat Studio 是给 Codex 等支持 Agent Skills 的工具用的制作工作流。不绑定 Blender：你可以从草图开始，也可以导入有合法使用权的 FBX，直接做适配和验收。它记住每一版验过什么、哪些功能还没实测，以及老买家如何升级。

## 从想法到交付

| 阶段 | 会留下什么 |
| --- | --- |
| 选品与设计 | 同类商品证据、原创设计稿、目标头像与版本、明确的验收条件 |
| 建模或导入 | 可编辑源文件、可复查的导出和渲染；已有模型可跳过建模 |
| Unity 与 VRChat 验收 | 按商品类型记录穿模、挂点、菜单、碰撞或同步测试，分清本地和联机结果 |
| BOOTH 发布与更新 | 下载 ZIP、日文安装和升级说明、商品文案、上架后的价格和版本核对 |

举例：**披肩**要看抬手时上臂是否穿出布料，低头时发尾会不会卡住领口；**合照道具**要从另一位玩家的画面确认能看到同一轮倒数。两者都不是看一张漂亮渲染图就算验收通过。

## 快速开始

把 Skill 安装到 Codex 的用户目录，和商品仓库分开（macOS / Linux）：

```sh
mkdir -p "$HOME/.agents/skills"
git clone https://github.com/Ostrovsky2056/vrchat-studio.git "$HOME/.agents/skills/vrchat-studio"
```

再打开你的商品项目，在 Codex 中调用 `$vrchat-studio`。非 Codex 宿主可以直接指定读取 [SKILL.md](SKILL.md)。先试一个不涉及上架的请求：

> 用 `$vrchat-studio` 做一件 PC VRChat 的冬季短披肩。我已有合法的目标头像和 FBX，不用重新建模。先输出适配计划和测试包，用正侧背、抬手、低头的证据验收；停在 BOOTH 草稿，不发布。

### 两个可独立运行的检查

从任意目录运行（Python 3.9+，无额外依赖）：

```sh
python3 "$HOME/.agents/skills/vrchat-studio/scripts/doctor.py" /path/to/unity-project
python3 "$HOME/.agents/skills/vrchat-studio/scripts/release_gate.py" /path/to/release.json
```

- **`doctor.py`**：只读检查 Unity 工程结构、编辑器版本和声明的包。不安装软件或修改工程。
- **`release_gate.py`**：对照 [发布记录格式](references/manifest.md) 检查最终 ZIP 的 SHA-256 和对应证据。包改了，旧证据不会自动算数。脚本通过不代表获得了发布授权。

Windows 上可把 Skill 放在 `%USERPROFILE%\.agents\skills\vrchat-studio`，用 `py -3` 运行脚本。团队若需把 Skill 随产品仓库提交，应复制固定版本的文件，不复制 `.git`。

## 商品项目如何用 Git

商品项目与 Skill 分开管理：在 `feature/v0.1.0` 开发，从它切出 `release/v0.1.0` 做验收和打包，通过后合入 `main` 并打 `v0.1.0` 标签。发布记录同时保留提交与 ZIP 的 SHA-256。[查看完整分支规范](references/git-workflow.md)。

## 验证范围

- 当前两项工具是**环境预检**和**发布记录检查**。建模、Unity 操作与 BOOTH 发布由代理借助实际可用的工具执行；这个仓库不提供一键上架程序。
- Windows Unity 工程的预检已跑过，发布检查含 7 个自动化测试。**尚未用这套 Skill 从零跑完一个新品的联机验证与发布**，也不声称支持其他市场。
- 不附带付费头像、Unity / VRChat SDK 或商品素材。没有联机证据就不要写「联机通过」。更新原商品时，默认保留旧下载文件。

## English overview

**VRChat Studio** is an Agent Skill for creating VRChat products: outfits, hair, accessories, worlds, and source assets. It guides market research, original design, tool-agnostic asset production, evidence-based QA, buyer documentation, and listing updates. **BOOTH is the only marketplace supported in the v0.1 series.**

Install the Skill in your user-level `$HOME/.agents/skills/vrchat-studio`, separately from the product repository, then invoke `$vrchat-studio` from the product project. Start with a prototype or a draft and explicitly specify which results you need. Blender is optional; a legally usable model can be imported directly. The included scripts check Unity project metadata and the consistency of release evidence. They don't validate live multiplayer, upload assets, or publish listings.

[Workflow](SKILL.md) · [QA guide](references/qa-release.md) · [BOOTH listing and upgrade guide](references/listing-updates.md)

MIT-licensed. Not affiliated with VRChat or BOOTH.

