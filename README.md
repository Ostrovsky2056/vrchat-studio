# VRChat Studio

**从一个 VRChat 商品点子，到可安装、可验收、可更新的 BOOTH 下载包。**

[English](README.en.md) · [安装](#1-安装-skill) · [跟做一个商品](#2-跟做一个商品) · [跑一次发布检查](#8-用真实文件跑一次发布检查) · [常见问题](#常见问题)

**当前版本：v0.1.3 · 商品平台：BOOTH · 许可证：[MIT](LICENSE)**

VRChat Studio 是一套 Agent Skill。它教 Codex 等工具怎么做选品、设计、制作、验收与交付，附带两个可以自己运行的 Python 检查。你可以只用它做设计，也可以一直做到上架，不必从头重复已经验过的阶段。

它不自带商品模型，不会替你购买素材或登录店铺，也不会因为测试脚本亮绿灯就自动发布。**如果你已有允许使用的 FBX，不用装 Blender 来重复建模。**

## 0. 先弄清楚你要交付什么

第一次跟做，建议选一个**PC VRChat 头像用合照小道具**：它在右手，菜单按下后显示 **3 → 2 → 1 → ★**。它给合照提示，不自动拍照。第一轮只做测试包和 BOOTH 草稿，不急着发布。

| 需要什么 | 什么时候需要 |
| --- | --- |
| Git、Codex 或兼容 Agent Skills 的工具 | 安装 Skill、保存版本、让代理按步骤做事 |
| Python 3.9+ | 运行环境预检和发布记录检查；不需要安装 pip 依赖 |
| [VRChat Creator Companion](https://vcc.docs.vrchat.com/)（VCC）和它要求的 Unity 版本 | 制作可装到 VRChat 的 Prefab。做头像用品选 **Avatars** 项目；做场景选 **Worlds** |
| 允许使用的测试头像，以及你的原始模型、材质 | 做头像适配时才需要。已有可用模型就导入；没有才用 Blender、Maya 或其他建模工具从零做 |
| VRChat PC 客户端、第二位观察者、BOOTH 卖家账号 | 分别用于实机、多人同步和实际发布。只做本地草稿，不需要立刻准备这些 |

**卖的是通用 3D 源文件？** 到文件重导入、目录检查和打包就可以，不必创建 Unity 工程，不要标成「VRChat 即装即用」。

## 1. 安装 Skill

把 Skill 装在用户目录。**不要在商品仓库里再 clone 一个 Git 仓库。**

macOS / Linux：

```bash
mkdir -p "$HOME/.agents/skills"
git clone https://github.com/Ostrovsky2056/vrchat-studio.git "$HOME/.agents/skills/vrchat-studio"
ls "$HOME/.agents/skills/vrchat-studio/SKILL.md"
```

Windows PowerShell：

```powershell
New-Item -ItemType Directory -Path "$HOME\.agents\skills" -Force | Out-Null
git clone https://github.com/Ostrovsky2056/vrchat-studio.git "$HOME\.agents\skills\vrchat-studio"
Test-Path "$HOME\.agents\skills\vrchat-studio\SKILL.md"
```

Windows 最后一行应显示 `True`。已经装过？先在原 Skill 目录执行 `git status --short`；工作区干净时再跑 `git pull --ff-only`，不要重新 clone 或覆盖自改文件。

回到**商品项目**打开 Codex，输入 `$vrchat-studio`。能在 Skill 选择器看到它就算装好；看不到时重启 Codex，再核对路径里有没有多套一层文件夹。[Codex Skill 官方说明](https://learn.chatgpt.com/docs/build-skills)

## 2. 跟做一个商品

先建一个独立的商品目录，把下面这段交给 Codex。把方括号里的内容换成自己的路径；没有文件的项直接写「没有」。

```text
用 $vrchat-studio 帮我做一个 PC VRChat 头像用合照倒数牌，目标版本 v0.1.0。
商品项目：[项目目录]；合法测试头像：[名称、版本、已导入的位置]；模型：[FBX 路径，或没有]。

需求：道具固定在右手，菜单有显示、隐藏和开始。
开始后显示 3、2、1 和星标，隐藏时取消，本身不拍照。
只支持明确验过的 PC 端和头像，不承诺 Quest 或其他端。

先给我一份简单选品和设计说明。可用现有模型就跳过新建模。
在独立测试工程中做 Prefab，保存导入日志、菜单和动作的验收证据。
最后给我 ZIP、日文安装说明和 BOOTH 文案草稿。先不发布。
```

**这一关的结果：** 一页简报，写清卖给谁、买家拿到什么、哪些功能没承诺、怎么判断失败。对标商品时，可以看售价和公开的收藏指标，不能把它们写成销量。素材来源和销售包可否再分发，在建模前就记下来。

按产品类型调整测试：披肩重点看抬手和坐下，头发看低头、转头和绒领相交，小物看挂点和开关，场景看出生点、走路碰撞和联机交互。详细见 [设计参考](references/research-design.md)。

## 3. 给商品开 Git 分支

**Skill 仓库**只保存通用流程；**商品仓库**保存你自己的源文件、Unity 配置、说明和提交历史。商品仓库通常先本地或私有使用。

新空项目在商品目录运行：

```bash
git init -b main
git commit --allow-empty -m "Initialize product repository"
git switch -c feature/v0.1.0
git status --short --branch
```

末行应显示 `## feature/v0.1.0`。如果 Git 提示身份没有配置，在这个独立仓库设置自己的提交名和邮箱后再重试。**已有 Git 仓库不要重新 init 或提交空记录**：先看 `git status --short --branch`，确认没有别人的未提交修改，再从已验收的 `main` 开新版本分支。

自己的模型、材质、Unity 资源的 `.meta`、依赖声明和相关设置可以纳入版本管理。Unity 的 `Library/`、`Temp/`、账号凭据和无权再分发的头像包不要入库。不要为了省事把未经检查的目录整批暂存。每次提交前看 `git diff --cached --name-only`。

分支规则：`feature/v0.1.0` 做功能 → `release/v0.1.0` 修发布阻塞、跑验收、打包 → 通过后合入 `main` → 打 `v0.1.0` 标签。详见 [Git 分支与版本规范](references/git-workflow.md)。

## 4. 准备 Unity 测试工程

1. 用 VCC 建一个独立的 **Avatars** 测试工程。场景产品改建 **Worlds** 工程。版本使用 VCC 当下提示的兼容版，不从旧教程照抄版本号。
2. 打开工程。先导入你有权使用的测试头像；服装或道具用到的着色器、Modular Avatar 等依赖只按需装。已有 FBX 时核对比例、朝向、材质和骨骼，缺什么补什么。
3. 在命令行运行只读预检，把路径换成目录而不是 `.unity` 文件：

```bash
python3 "$HOME/.agents/skills/vrchat-studio/scripts/doctor.py" "/path/to/UnityProject"
```

```powershell
py -3 "$HOME\.agents\skills\vrchat-studio\scripts\doctor.py" "D:\YourUnityProject"
```

**看什么：** `unity_project` 应为 `true`，`editor_version` 有值，`read_errors` 是空列表。它只读取项目目录和 SDK 声明，没测试编译、授权或实际可装性。打开 Unity，看 Console 有无红色编译错误，再往下做。

## 5. 做 Prefab 和验收

让代理在测试工程里完成右手挂点、菜单、倒数状态和显示切换，保留可编辑源文件。要求同时交付：**一个可安装 Prefab、一个干净工程导入记录、两张明暗对照，以及按下开始后各状态的记录。**

| 关卡 | 怎么测 | 什么算通过 |
| --- | --- | --- |
| 干净导入 | 把导出的测试包导入另一个只有必要依赖的项目 | 没有缺 Shader、Prefab 引用或脚本错误；菜单显示正确 |
| Unity 行为 | 挂到约定的头像，操作显示、开始、隐藏、再次开始 | 右手位置正确，3/2/1/★ 顺序正确，隐藏能取消 |
| 客户端单人 | 在支持的 PC 端用 [VRChat Build & Test](https://creators.vrchat.com/avatars/creating-your-first-avatar/) 试戴 | 自己能看到正确效果；长时间或重复触发没有明显异常 |
| 客户端多人 | 在已获授权的线上测试里，让另一位玩家在同房间观察 | 对方看到同一轮倒数和星标；重触发、重进以及明暗两处结果有记录 |

**Unity 模拟不等于客户端实测；Build & Test 的本地头像只对自己可见。** 如果无法多人测试，把状态写成「未验证」，别用截图或同步参数配置来冒充。是否带限制发布由店主对本次版本决定，并且要在商品页说明。详细见 [验收指引](references/qa-release.md)。

## 6. 从验收包走到买家包

1. 在 `feature/v0.1.0` 把制作改动提交完，再用 `git switch -c release/v0.1.0` 切发布候选。只修发布阻塞，不再加新功能。
2. Unity 内按 [官方导出说明](https://docs.unity3d.com/Manual/AssetPackagesCreate.html)，选**自己商品的资产**导出 `.unitypackage`。别默认打包所有依赖；如果 Unity 选入了超出商品范围的文件，逐项取消，并在说明中写明买家要另装的依赖。
3. 从新目录打最终 ZIP，并拆开检查一次：

```text
your-item-v0.1.0.zip
├── your-item.unitypackage
├── README_JA.md       安装步骤、依赖、支持端和限制
└── UPGRADE_JA.md      有旧版才需要：如何替换、保留原配置
```

4. 用最终包再做一次干净导入；别用开发工程已经有的依赖遮住缺件。留证据文件、发布候选的 Git 提交和最终 ZIP 校验值。包改了，即使文件名和版本号没变，旧证据也不能直接用。
5. 归档源文件和测试原件；不把付费头像、SDK、Unity 整个项目、未审查的脚本和制作缓存塞进买家 ZIP。

## 7. 建立发布记录

在**私有发布工作目录**放 `release.json`、ZIP 和证据文件。别把真实买家的资料、账号信息或原始日志推到公开仓库。最小字段见 [发布记录格式](references/manifest.md)。

- `licenses`：列出随包文件，以及你有权销售或再分发的理由。
- `package_contents`：记录解压核对、文件清单和说明文档。
- `local_qa`：记录干净导入、功能测试和实际通过的环境。
- `claimed_client_behavior`：记录商品页承诺的客户端行为。如果承诺别人能看到，就需要第二观察者的证据。暂未测就填 `pending`，不能编一个 `pass`。
- 每个证据项都要绑最终包的 `artifact_sha256`。另记商品 Git 提交号、Skill 提交号和版本，方便以后查是谁用哪份规则出的包。

拿到 ZIP 的哈希可以用 `shasum -a 256 your-item.zip`，Windows 可用 `Get-FileHash -Algorithm SHA256 your-item.zip`。把同一份 SHA-256 小写值填到记录中。脚本只检查**证据是否齐、是否指向同一个包**，不替你判断证据是否可信，不接管店铺。

## 8. 用真实文件跑一次发布检查

对**自己的发布记录**，在任意工作目录运行：

```bash
python3 "$HOME/.agents/skills/vrchat-studio/scripts/release_gate.py" "/path/to/release.json"
```

```powershell
py -3 "$HOME\.agents\skills\vrchat-studio\scripts\release_gate.py" "D:\YourRelease\release.json"
```

- `"evidence_consistent": true`：记录匹配，不等于允许上架。仍要核对授权、文案和测试过程。
- `claimed_client_behavior: not passed`：客户端证据没有通过；继续实测，或在店主明确接受本版例外后，留下授权记录并如实写明公共说明。
- `Artifact digest mismatch`：ZIP 在取证后变了，先检查为什么，再重新验包。
- `evidence missing`：看证据文件是否为空，位置是否相对 `release.json`，路径是否跑出了工作目录。

**没有 Unity 也想先看它怎么挡住错误？** 进入 Skill 目录，运行自带测试：

```bash
cd "$HOME/.agents/skills/vrchat-studio"
python3 -m unittest discover -s tests -v
```

Windows 在同一个目录用 `py -3 -m unittest discover -s tests -v`。应看到 `Ran 7 tests` 和 `OK`。它会用临时文件检查七种情况，包括改包、缺证据、未测联机和不可豁免的许可检查；不会接触真实商品或账号。

## 9. 上架 BOOTH，然后再更新

**只需草稿时停在这里：** 编好名称、分类、图片、价格、测试范围说明和正式 ZIP，不点公开。准备发布时，在店主授权下操作以下步骤：

1. 在 BOOTH 卖家后台新建数字下载商品，或打开指定的原商品。传 ZIP 和真实的商品图，说明图是 Blender 实渲、Unity 预览还是客户端实拍。
2. 用日文列清楚支持端、目标头像、配套软件、是否联机实测、哪些东西没有附送。买家实际点击下载前要能知道这些限制。
3. 保存发布后重开卖家页和公开商品页：核对价格、可见性、图片、版本和下载文件是否勾选。卖家页保存成功但公开页还旧时，不要先说上线。
4. 验过的候选合入 `main`，确认内容仍等于验过的版本，再打标签：

```bash
git switch main
git merge --no-ff release/v0.1.0
git tag -a v0.1.0 -m "Release v0.1.0"
```

受保护的 `main` 用仓库的 PR 流程。合入内容有变化就重验；不要移动已经发出去的标签。Git 合并和 BOOTH 发布是两件事，需要分别核对。

**免费升级怎么办？** 在同一个商品追加新版下载文件，保留旧包和原价格。拿一个先装过旧版的测试头像按买家步骤升级，确认新旧菜单不重叠、无关开关没丢；写进 `UPGRADE_JA.md`。BOOTH 删掉旧文件会影响老买家下载，别把「追加新版」误操作成「删除旧版」。[BOOTH 官方换档说明](https://booth.pixiv.help/hc/ja/articles/115003627093)

## 常见问题

- **一定要 Blender 吗？** 不用。建模用你手头合适的软件，已有合法模型就直接导入。纯 3D 资产也不强制 Unity。
- **它会自己操作 Unity 吗？** 有可用的编辑器、命令行或已授权的控制能力时，代理可以执行；这个仓库只自带只读预检与发布记录检查，不内置自己的 Unity 控制器。
- **支持 BOOTH 以外的平台吗？** v0.1 系列只整理了 BOOTH 的商品与更新流程。其他市场尚未实现。
- **v0.1.3 到底验了什么？** Windows Unity 工程的预检和 7 项发布规则测试。还没有使用这套 Skill 从零做一个新品并完成真实 VRChat 联机和 BOOTH 发布的完整跑通记录。

[Skill 入口](SKILL.md) · [工具脚本](scripts/) · [测试](tests/) · [贡献建议与问题](https://github.com/Ostrovsky2056/vrchat-studio/issues)

MIT。与 VRChat 或 BOOTH 无官方关联。

