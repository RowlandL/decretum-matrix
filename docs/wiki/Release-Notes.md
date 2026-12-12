# Release Notes

## beta1.2.7

- F17 前言解析一致性：有 PyYAML 与无 PyYAML 两后端在重复键（顶层及 `metadata`）、空 `metadata:`、未知嵌套、非法缩进、缺失冒号空白、裸日期/隐式标量和无效字段上判定一致，统一拒绝，不做扁平化“修正”；71 例双后端回归矩阵全部通过（56 例一致 + 15 例复杂 YAML 边界）。
- 无 PyYAML 时，块标量、流式集合、锚点/别名与序列等复杂 YAML 保持 fail-closed 并明确提示需安装 PyYAML；未新增 YAML 引擎或哈希校验脚本。
- 顺带修复 `beta1.2.6` F14 引入的并发回归：`ShiguanRecall.recall()` 仅在冷启动尚未发布快照时阻塞等待，已有已发布快照且另一重建持锁进行时直接保留既有快照返回，恢复 `check_shiguan_concurrency` 全绿。
- 同步补充 2026-12-13 后续重构目标语言路线（C++ / Node 替代 Python / Rust，`PLANNED_UNVERIFIED`），不改变 `beta1.2.7` 实现范围。
- npm 版本为 `1.2.7-beta.0`，继续使用 `beta` dist-tag；远端 Release、CI、GitHub Packages 与 Wiki 状态以发布后回读为准。

## beta1.1.2

- 当前发布线统一为 `beta1.1.2`；根 `package.json` 继续保持 version-neutral 的
  `0.0.0-private`，历史 beta1.1.1 及更早记录保留。
- 新增已存在全局 npm 包的显式替换安装路径；默认拒绝覆盖，明确选择替换时才移动旧包并
  安装候选包。
- 全局 npm 替换备份清单使用相对 npm prefix / 备份根的路径字段，根 shim 只做快照记录，
  绝对路径仅作为当次宿主证据。
- 安装投影清理覆盖当前源码清单中的 repository-only/source-only 精确残留，保留未知用户
  文件和目录型私有数据。
- npm 版本为 `1.1.2-beta.0`，继续使用 `beta` dist-tag；远端状态以发布后回读为准。

## beta1.0.8

- 状态：发布阶段（M5）全量门禁 22 项与 Phase 2/3/4 新增独立 check 全绿（本机环境受限项另述）；
  `release/beta1.0.8` 收据与版本锚点已同步，source-final / install-host-closeout 收据绑定当前 HEAD。
- 范围：领域化账册与审计、统一编号 receipt、谱系防过拟合、IKU 受控修复、结诏冲突/过期、
  GBrain 记忆治理、Codex host proof 模型路由（含 fresh-session 回读证明）与 MCP 12 工具矩阵。
- 本机环境遗留（正式安装机复验）：check_active_copy_hashes 仅余 4 个受保护史馆锚点 extra；
  check_codex_agent_roles / check_court_agent_config --live-runtime 的 Codex 配置
  （agents.max_depth=4、v2 bounds/保留 schema）未在本机应用，ensure_court_agent_config 判定
  REMINDER_ONLY 非阻塞。
- 外部 tag、GitHub Release、npm 远端状态与宿主实际加载仍由对应回执证明；本条不替代
  capability evidence 或外部发布回执。

## beta1.0.7

- 状态：源码阶段已完成收尾，`release/beta1.0.7` HEAD 为 `2571178`，作为 beta1.0.8 开发基线。
- 收尾范围：安装收据绑定、宿主/运行验证、只读 stdio MCP、统一 manifest/registry 投影和历史兼容边界。
- beta1.0.7 的 MCP、宿主加载和外部发布状态仍按代码、typed test、安装投影、runtime receipt 及各自远端回执分别核验；本条不替代 capability evidence 或外部发布回执。

## beta1.0.6

- 原生宿主回执绑定运行身份、统一入口、请求路径与宿主生命周期。
- 分层 dispatch/reuse 增加结构化证据，记忆分类补齐置信度、并列、否定和未知待审路径。
- 五处安装投影与明示授权的 Qoder 投影由源码侧独立哈希门禁验证，校验器不进入安装后的加载或运行面。
- npm 版本为 `1.0.6-beta.0`，继续使用 `beta` dist-tag；远端状态以发布后回读为准。

## beta1.0.5

- npm 版本更新为 `1.0.5-beta.0`，作为新的 GitHub Packages 载体发布。
- 首次安装仍会自动安装或复用 `zellij` 与 `squad`，并在回执中保留致谢和仓库链接。
- macOS / Linux 安装路径与依赖资产选择随 npm 载体同步更新，安装后依旧不引入任何哈希校验类脚本。

## beta1.0.4-hotfix-v1

- `cft0808/edict` 的工程参考记录恢复进入 ZIP、npm 载体和五处安装投影。
- 该记录安装后冻结为只读；发行更新可覆盖后再次冻结。
- 它不是运行依赖，不重新引入安装后的哈希校验行为。
- 层级回执改用清单路径来源证明，修复仍读取旧摘要字段的启动/准入断点。
- 仅源码维护的记忆服务/检查脚本不再注册为公开 CLI 兼容命令；superCC（高级执行）证据改用
  路径和身份绑定。
- 归档收据校验保留编号、路径、谱系与归档身份，不再要求旧摘要字段。
- npm 版本为 `1.0.4-beta.0.hotfix.1`，保留 `1.0.4-beta.0` 的不可变历史。
- 安装文档和运行 reference 改为 Windows/macOS/Linux 路径矩阵，不再把
  `%USERPROFILE%`、`%LOCALAPPDATA%` 或 Windows Task Scheduler 语义写成通用路径。
- 首次 npm 安装会安装或复用高级执行依赖 `zellij` 与 `squad`；安装回执写入对
  Zellij 与 squad 开源项目的感谢和仓库链接。
- macOS/Linux 发布包使用同一角色、记忆和五处投影结构，只调整平台路径、工具资产
  和安装说明；不引入安装后的哈希校验脚本。

## beta1.0.4

- 短回复恢复为真实 `归档` 路径：即使没有持久写入，也会留下轻量
  `记忆实录` 和 `记忆裁定`。
- 授权级别恢复为“授权 + 解释”的选择样式，并把 `serial/parallel` 作为独立
  选择层，适合支持方向键或鼠标点击的客户端。
- 安装面继续收敛到 manifest 投影的运行面，旧 active-copy 校验门不再作为
  默认安装后步骤出现。
- Hermes 共享记忆归档修复：旧 locator 已是 junction 且指向 canonical 根时，
  不再因缺少旧 cutover 凭据导致编号和古制谱系退化。
- 空白机 npm 首次安装仅保留结构性 ZIP 安全检查；临时 bootstrap 校验器若启用，
  必须在运行时投影前删除，安装后的 skill 不保留发布校验文件。

## beta1.0.2

- Skill 定义收敛为围绕任务诏令的多-agent 协作体系；正式任务默认分层治理，
  闲聊、轻量交流、正式任务、纠正、延续和主动归档按场景分流。
- `beta0.5.9` 已有能力和用户明确新增功能不得因提速被删除；项目级发布/安装/
  法律/package gate 不进入普通 Skill 启动链。
- 记忆基础记录、GBrain 整理沉淀、Git 联邦管理分层保留；GBrain 不替代基础召回，
  Git 联邦只作为显式记忆管理面。
- `approval|autonomous|super` 与 `serial|parallel` 分开记录和验证；主管统筹执行部门
  仍要求按层级下派必要执行部门。
- CLI 外部目录运行修复为调用者相对路径解析；项目 check/release 命令仍使用代码根。
- npm 版本为 `1.0.2-beta.0`，继续使用 `beta` dist-tag；远端状态以后续回读为准。

## beta1.0.1

- authority 精确为 `approval|autonomous|super`，behavior 精确为
  `serial|parallel`；两者正交，六种组合均有结构化回归。
- 普通 super parallel 只走 native；superCC（高级执行）使用独立入口、task store、dossier、
  transport、admission 和 lifecycle，不与 native 共存、切换或回退。
- 修复 semantic template 生产者/消费者不一致；无效 authority revision 在准入前
  fail closed，保持零 dispatch 与无手工绕过。
- capability snapshot 在分层治理审议前解析并缓存，覆盖 skill、MCP、plugin、CLI 和
  script 建议，无需为只读 snapshot 派生角色。
- npm 版本为 `1.0.1-beta.0`，继续使用 `beta` dist-tag。

## beta1.0.0-hotfix-v2

状态：Windows npm online-install 修复候选；最终状态由新 tag、Release、npm 与
空白机回执证明。

### 主要修复

- npm Python launcher 在入口统一使用 UTF-8 stdout/stderr，避免 GBK 控制台打印
  结构化 postinstall receipt 时触发 `UnicodeEncodeError`。
- 新增严格 GBK stream 行为回归，直接验证 `U+FFFD` 能以 UTF-8 输出。
- npm 版本为 `1.0.0-beta.0.hotfix.2`；已发布 v1 保留不可变并由 v2 取代。

### 保持不变

- ordinary/superCC（高级执行）carrier pointer 与 CLI archive receipt 修复沿用 v1。
- 安装命令、五处安装、许可、pending/private 零访问与记忆保护边界不变。

## beta1.0.0-hotfix-v1

状态：hotfix source candidate；安装、tag、GitHub Release 与 npm 由最终发布回执证明。

### 主要修复

- 普通 `super并行` 与 superCC（高级执行）改为独立结构化选择：共享角色 profile 不拆分，
  carrier pointer 分别指向普通 dossier 与显式可见 dossier。
- 普通 Codex role/probe 不再加载或回显 superCC、squad、zellij 与可见拓扑。
- 统一 CLI 的 `shiguan archive-checkpoint`（记忆归档命令）输出带哈希的结构化回执；归档编号、
  古制谱系和作业 AI 只能逐字取自该回执。
- 完整 root+dossier+profile 预载最大 20,173 bytes；cold/warm p50 提升
  88.60%/99.33%，保持单解释器快速路径。
- hotfix npm 版本为 `1.0.0-beta.0.hotfix.1`，不覆盖 `1.0.0-beta.0`。

### 保持不变

- 安装命令：`npm install @rowlandl/decretum-matrix@beta --registry=https://npm.pkg.github.com`。
- canonical skill/invocation：`decretum-matrix` / `$decretum-matrix`。
- pending/private 正文保持零访问，记忆实录不被安装覆盖。

## beta1.0.0

状态：已发布基线 + coverage revision source accepted。原 tag、五项 GitHub 资产与
npm `1.0.0-beta.0` 保持首次发布证据；覆盖候选、安装和再次发布由新回执证明。

### 覆盖修订

- shared `references` 增加 local-only Git 管理 hub，严格 allowlist 且无 remote。
- Codex/Claude Code/Hermes 原生记忆保持独立仓库，通过 registry、双向 link、
  native/shared commit 和 paired receipt 形成可验证联邦。
- 空白机只读探测不写入；显式授权后创建三类 canonical memory root 并统一纳入记忆中枢。
- GBrain recall 携带路径裁剪后的 Git provenance，仍为 advisory、无执行权。
- GitHub 每版 Release 改为简短说明，beta1.0.0 设为 Latest；README 恢复品牌图标。

### 当前边界

- 当前源码分支：`release/beta1.0.0`。
- 已接受前序版本：`beta0.5.13`。
- 版本直接从 `beta0.5.13` 跳至 `beta1.0.0`；未创建任何中间 beta0.5.x
  release 或第二 worktree。
- 43 项 candidate source step 均有 PASS 证据；live install/runtime 仍由后续门验证。
- 当前 GitHub Release metadata 已更新；覆盖 tag/资产/npm 尚未执行。
- pending/private 正文保持零访问。

## beta0.5.13

状态：source candidate。外部 tag、GitHub Release、npm、资产和最终安装只在
对应发布回执完成后标记成功。

### 主要变化

- 新增 `decretum-matrix` npm 可执行入口和惰性统一 CLI，保留既有命令兼容。
- 新增单解释器 `court open --fast`、最终复核/主协调结果归属和正式性能门禁。
- 覆盖安装改为受管公开文件的持久备份、原子替换、失败自动回滚和显式恢复。
- 根 skill/role preload 最大 19,360 bytes；cold/warm p50 分别提升 88.55%/99.34%。
- 清理当前产品显示名、canonical package root、legacy help 与 release policy 漂移。

### 保持不变

- 安装命令：`npm install @rowlandl/decretum-matrix@beta --registry=https://npm.pkg.github.com`。
- canonical skill/invocation：`decretum-matrix` / `$decretum-matrix`。
- 记忆实录与 private/pending 正文不被覆盖或读取。
- beta0.5.12 已发布工件保持不可变。

## beta0.5.12

状态：release preparation。外部 tag、GitHub Release、npm 与线上 Wiki 只在各自
发布回执完成后标记成功。

### 主要变化

- 修复 shared Shiguan 与 Obsidian 迁移后的 canonical 路径和 daemon discovery。
- 恢复 protected Shiguan anchors，并保持 legacy runtime semantic bootstrap 可恢复。
- 收敛 host-memory/child-trace 验收和 synthetic-secret package fixtures。
- 把源码、SBOM、artifact 和 npm candidate 身份对齐到 beta0.5.12。
- 修复宿主旧 skill locator/repair hold，并增加全新会话的真实 invocation smoke。
- README 收缩为普通用户入口，详细资料迁到版本化离线 Wiki 源。

### 保持不变

- canonical skill/invocation：`decretum-matrix` / `$decretum-matrix`。
- ZIP internal compatibility root：`court-capability-router/`。
- community license：`AGPL-3.0-only`。
- pending/private body access：`NO`。

## beta0.5.11

GitHub prerelease、npm `0.5.11-beta.0`、dist-tag 与 online install smoke 均已完成。
该版本的上传资产保持不可变；beta0.5.12 通过新 candidate 和新发布回执交付。
