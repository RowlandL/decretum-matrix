# Changelog

## beta1.2.7 - 2026-12-13

- F17：重复键、空 `metadata:`、未知嵌套、非法缩进和无效字段在有 PyYAML 与无 PyYAML 两种环境下判定一致，统一拒绝，不做扁平化“修正”。
- 无 PyYAML 时，块标量、流式集合、锚点/别名和序列等复杂 YAML 仍然拒绝，并明确提示需安装 PyYAML；没有新增 YAML 实现。
- 顺带修复 `beta1.2.6` F14 引入的并发回归：`ShiguanRecall.recall()` 仅在冷启动尚未发布快照时阻塞等待重建；已有已发布快照且另一 `build` 正在持有构建锁时，热查询直接返回当前已发布快照而不死锁等待。
- 2026-12-13 的 C++ / Node 后续重构路线仍是计划（`PLANNED_UNVERIFIED`），本版没有实现，也不把它记为完成。
- npm 派生版本为 `1.2.7-beta.0`。GitHub Release、CI 与 GitHub Packages 以各自回执为准。

## beta1.2.6 - 2026-11-17

- F14：warm 召回在返回结果前重新检查当前数据源的 size 与 mtime。索引变长或实时索引从无效变为有效时，下一次查询先重建。未变化的索引不重新编码。失效依据只有 size 与 mtime，没有新增摘要。
- F15：局域网密钥下载改为带管理令牌的 fetch，成功后再保存文件。无令牌或令牌错误仍由后端拒绝。失败提示为无权限或服务端原因，不再先显示正在下载。
- 2026-11-01 的条件召回、shadow 重排和追加式记忆仍是计划，本版没有实现，也不把它们记为完成。
- npm 派生版本为 `1.2.6-beta.0`。GitHub Release、CI 与 GitHub Packages 以各自回执为准。

## beta1.2.5 - 2026-11-17

- F13：史馆 Web 服务在现有 `service_actions` 空闲钩子上复用 `maintain_service_log`。异常日志沿用 8 MiB 上限和既有轮转记录。正常访问日志仍然静默。没有新增线程。运行期封顶新机制仍归 beta1.3.0。
- 发布基线接在已发布的 `beta1.2.4-hotfix-v1`（`c38eafd`）之后，并包含此前只在本地提交、尚未单独发布的 `fc87b83`：已授权写者可以重叠，执行根可以转移。原生请求构造复用同一次任务历史读取。
- npm 派生版本为 `1.2.5-beta.0`。GitHub Release、CI 与 GitHub Packages 以各自回执为准。

## beta1.2.4-hotfix-v1 - 2026-11-13

- `doctor` 按所选安装副本的公共命令清单核对 MCP 工具，分别验证现代与旧版协议；未配置或探测失败仍如实报告。
- `fix update` 恢复从源码生成只读投影预演，不需要候选包；`--apply` 仍要求候选包、事务绑定和安装验收。
- 开发基线为 `beta1.2.4`（`7943c8d`）；npm 候选版本为 `1.2.4-beta.0.hotfix.1`。远端发布与 CI 待验收。

## beta1.2.4 - 2026-11-13

- F11：可选宿主配置只有在回滚回执和文件读回核验通过后才报告 `ROLLED_BACK`；无法确认恢复时报告 `RECOVERY_REQUIRED` 并保留恢复材料。可选配置结果不撤销成功的技能投影。
- F21：README 和安装 Wiki 补齐首装所需的 Codex 配置、显式投影和安装回执验证步骤。未改变安装策略。
- 开发基线：`beta1.2.3-hotfix-v3`（`4c825f3`）。npm 候选版本为 `1.2.4-beta.0`；外部发布与远端 CI 待验收。

## beta1.2.3-hotfix-v3 - 2026-11-12

- Linux 兼容性修复：召回链空实时索引不再静默生效，无效索引显式告警并回退本地语料；实时索引与语料均不可用时保持 fail-closed。
- 安装事务收尾自检活动 npm prefix（npm root --global / npm_config_prefix / ~/.npmrc）与 PATH 入口绑定，未命中的收据标 `partial_install` 并附修复指引。
- 发布完整性修复：skill-identity 清单支持从当版 SKILL.md 重算摘要（--regenerate-skill-digest）；payload 清单检查对失准绑定 fail-closed；发布门对打包产物强制运行 skill identity 检查器。
- 身份契约要求的 3 个脚本（check_court_agent_lifecycle、check_court_office_assignment_binding、commands/migrate_legacy_skill_locator）重新随包分发并进入安装投影。
- npm 打包器兼容本机工具链：仓库源探测固定 git locale（LC_ALL=C）；`npm pack --json` 同时接受 npm≥11 的对象输出与旧版数组输出。
- GitHub Packages 安装包版本为 `1.2.3-beta.0.hotfix.3`。doctor 的用户级 npm prefix 探测属根仓库 repo-control 改动，不随本子版本发布。
## beta1.2.3-hotfix-v2 - 2026-11-09

- 修复 Issue 01 根因：CLI 未列出合法 `--trigger` 值。checkpoint、verify、quarantine 的帮助与错误提示直接复用现有枚举。
- 非法值在参数解析阶段报告收到的值和允许值，先于任务读取与账本写入；完整性验证保持。
- 增加合法值、跨操作非法值、原始错误输入及无写入回归。登记沿用既有简明流程，不增加层或门禁。
- GitHub Packages 安装包版本为 `1.2.3-beta.0.hotfix.2`；原版本保留。源码、安装、CI 和发布状态以各自回执为准。


## beta1.2.3-hotfix-v1 - 2026-11-03 (packaging-only hotfix; product behavior identical to f4852e6)

仅版本包装，不含产品行为改动：`f4852e6` 已接受的维护修复（Windows 8.3 安装身份、binding 物理路径比较、路径中部 `~` 字面处理、npm 缺省宿主结构化 N/A 报告）原样承载。

- 活跃发布标识同步为 `beta1.2.3-hotfix-v1`：`VERSION`、`SKILL.md` 元数据、`.codex-plugin/plugin.json`、`SBOM.spdx.json`、`release_payload_manifest.py` / `package_skill.py` / `check_release_legal.py` / `check_release_metadata.py` 常量与 `build_release_artifacts.py` 自测、README 与安装指引、GitHub 发布简报。`VERSION_CORE` 保持 `1.2.3`，npm 派生版本为 `1.2.3-beta.0.hotfix.1`。已发布的 `beta1.2.3` tag/Release 资产与 npm `1.2.3-beta.0` 保留、不覆盖。
- publisher 热修支持：`.github/workflows/publish-packages.yml` 接受 `betaN.N.N-hotfix-vN`，并按与 `scripts/build_npm_package.mjs` 相同的解析派生 `core-beta.0.hotfix.N`；receipt、integrity、同提交 CI 集合与 registry 回读门禁不变，`ci.yml` 检查集合未改。
- `release-manifest.json` 由既有生成器重建（`scripts/commands/release_payload_manifest.py --write`），未手工改写。
- 验证边界：tag、GitHub Release 资产、GitHub Packages 版本与真实宿主安装属于最终提交的独立回读，包装阶段为 NOT_RUN。

## Maintenance 2026-11-03 (same beta1.2.3 tree; no new version, no new tag, no published asset change)

Source defects fixed (product code):

- Windows 8.3 short names (`ADMINI~1`) are now handled as *installation identity* only: `shiguan_paths._same_installed_root` resolves and requires every path component to be reparse-free, and `court_mcp_server.main()` uses it for the installation-root binding check. The global `_same_lexical_path` keeps its lexical locator semantics, so a compatibility junction and its target remain distinct topology slots and a committed dual-junction receipt stays valid without rewrites.
- `refresh_capability_registry.installation_binding_errors` compares resolved path identities (canonical root, selected roots, primary root) after `_physical_directory` rejects reparse points, so a committed binding is not rejected over path spelling alone.
- `court_native_trace._static_niu_cat_read` rejects only a *leading* `~` (home expansion); a mid-path `~` from a Windows 8.3 short name is a literal path character.
- `court_codex_host_resolution` gains an explicit applicability report: a bare invocation on a host without both npm premises (shim on PATH and npm-native vendor binary) returns a structured `NOT_APPLICABLE_HOST_WITHOUT_NPM_CODEX` with exit code 3 instead of a traceback. The release-gate manifest is deliberately unchanged, so the step still fails closed and no PASS is claimed; enabling an official N/A needs a coordinated manifest/policy change plus review.

Test realism and regressions (no assertion removed, no timeout or threshold change):

- `check_shiguan_concurrency`: seed-window interception compares path identity; new `shared_root_topology_identity` probe requires a committed dual-junction topology receipt to stay valid with zero `shared_root()` writes.
- `check_court_mcp_server`: adds an 8.3-spelling acceptance probe and a junction-alias rejection probe for the installed entry, compares the recovery argv by resolved identity, and rejects Git commits by repository identity so the failed-commit path is observable again.
- `check_court_plan_artifacts`: the recovery argv assertion requires the exact interpreter and `-B` and compares the script path by resolved identity.

Environment residue (not a code defect):

- A stale `scripts/__pycache__/release_gate_manifest.cpython-314.pyc` (24002 B) tripped the zero-budget `generated_runtime` hard fail in `check_source_state_budget`. The artifact was removed and the contract was left unchanged; no current gate entry point recreates it.

Runtime-location finding (measured, contract untouched):

- `cli_performance`, `package_privacy_regressions`, `court_plan_artifacts` and `court_intervention_matrix` were re-run on a local-storage snapshot with identical bytes and the original budgets: rc=0 in 39 s, 157 s, 144 s and 110 s respectively. The earlier SMB/UNC failures are therefore runtime-location effects; no threshold, timeout or check was relaxed.

### Release payload manifest and maintenance docs sync (DONE)

- Release payload manifest synced with the existing producer (`scripts/release_payload_manifest.py --write`): the pre-write `--check` was stale (rc=2), the post-write `--check` is rc=0, and `release-manifest.json` moved 22 insertions / 22 deletions. Affected checks re-run green: `release_manifest` (9 s), `release_metadata` (1 s), `catalog_strict` (5 s), `quick_validate` (17 s), `portability` (43 s), `release_payload_manifest --check` (107 s).

## beta1.2.3 - 2026-11-02 (local development complete, local commit adf50f9; unreleased)

### Changed

- F10 安装入口定位：`bin/decretum-matrix.py` 先按公共 CLI 的既有全局规则消费 `--format`（含 `--format=...`），再定位子组；前置全局参数不再遮蔽 install 组。`format` 前置/置后/缺省三种排列均进入安装驱动并保持帮助与既有参数契约，非法取值与缺值给出明确的 `--format` 错误；非 install 组仍按缺 binding 失败关闭。
- F12 binding 提交锁：`scripts/install_current_agent_copy.py` 的 binding 提交改为复用既有 `court_file_lock.file_lock`，`O_EXCL` 哨兵删除。锁归属是活进程持有的 OS 字节锁，不是锁文件是否存在；持有者被 kill 后不再留下持久 `installation_binding_busy`，活跃持有者与 `installation_busy` 语义保持不变。
- 发布参数：`.github/workflows/publish-packages.yml` 的 `npm publish` 改传 `$PWD/release-assets/<tgz>` 绝对本地路径，避免裸相对路径被当作 hosted git shorthand（beta1.2.2 `github_packages.status=PUBLISH_FAILED` 的原因）；registry、dist-tag、receipt 校验、同提交 CI 前置与权限边界不变。
- court_runtime 提交路径：`_commit_task_event` 在一次持锁事务内只计算一次持久化文档，并把它同时用于 `ledger_pair_write` 前后像、写盘与提交后校验；不再对同一事务重复全量加载/规范化/序列化。schema、迁移、事务与前后像校验、300s 门禁与本版断言不变。

### Fixed

- F10（P2）：`--format text install ...` / `--format=json install ...` 不再误报 `installation_binding_missing_or_invalid`。
- F12（P2）：真实持锁子进程 kill/中断后，下一次正常 binding 提交成功；真实活跃持有者仍互斥（回归 beta1.1.9 F02 全过程锁范围）。

### Validation boundary

- 新增回归落在既有模块：`scripts/checks/check_install_current_agent_copy.py`（F10 隔离子进程排列矩阵、F12 真实持锁与 kill 释放、F02 锁范围）、`scripts/checks/check_release_gate.py`（隔离 npm 替身回放真实 workflow 的 `npm publish` argv）。
- `court_runtime` 300s 门禁（历史记录，非当前状态）：在隔离安装 binding 尚未建立时，隔离 HOME 下曾以 46.51s 提前失败（`installation_binding_path_invalid`），该次仅为前置失败，不构成门禁结论。随后在隔离 COMMITTED 安装上实跑同一 300s 门禁并通过：`check_court_agent_lifecycle` 86.68s rc0、`check_court_runtime` 135.61s rc0（上限 300s、断言集合与 CI 检查集合均未改；证据为 canonical `gate-runs.json` 与 `gate-logs/`）。提交路径另有 48 任务 / 3.72MB 账本 / 40 提交的量化（文档计算 80→40 次、墙钟 −27.4%），属辅助测量，不替代门禁。
- 未执行真实 GitHub Packages 发布、同提交 CI、真实宿主安装与真实 native runtime admission；相关能力保持 `PLANNED_UNVERIFIED`。

## beta1.2.2 - 2026-11-01 (candidate; SOURCE in development)

### Changed

- 公共边界三条规定一致成立：失败可见、查询白名单、参数严格。CLI 与 MCP 继续共用 `court_public_api.py` 与同一份命令权威清单，不新增第二套传输实现或泛化框架。
- 新增统一决策契约投影（`court.decision_contract` / `court.decision_project`）：覆盖决策位置、允许候选、provider、业务否定、abstain、错误码与宿主接续原因，只投影有界元数据，不复制私密消息。规则正例、合法否定、abstain 与宿主接续保持正常诊断；非法候选、未知决策位置等**输入/契约错误**属于操作失败，传播到 `exit_status`、`ok/isError` 与审计，不套用“合法否定”豁免。
- 新增职责/实例/显示名分离投影（`court.office_duty`）与统一任务骨架（`court.task_skeleton`）：职责正文、官署名与 profile 指针取自既有 standing profile（`agents/standing-officials/*.toml`），层级边取自既有 `court-dispatch-hierarchy.v1.json`，两者不一致即失败关闭；不新建身份表、状态账册或第二 resolver。实例层在无真实 assignment 前保持 `assignment_required`；显示名、CEO/COO 或人名不产生角色、权限或派遣边，任务扩展不能覆盖核心语义槽位。
- 决策投影严格化（R1/R4）：候选与固定文本元数据必须是非空、长度有界的字符串；对象、列表、布尔、数字与超长值一律按契约错误拒绝，不字符串化、不静默截断标识。证据引用改用独立规则（上限 512 字符），合法引用逐字保留（含内部空格），超长或非字符串直接拒绝，不生成不可定位的截断引用。
- 决策续办出口明确化（R2/R3）：宿主失败或宿主 abstain 投影为有界暂停出口（`pause_reason` + `resume_when`），不再把判断交回同一不可用宿主；未校准 `local_model` 的 allow/deny 规范投影为 abstain + `not_calibrated` 并由宿主判断，规则与缓存判决不受校准状态影响。
- 本次新增契约、文档与配置使用仓库/技能根相对路径；绝对路径仅作机器证据，历史绝对路径不在本版批量改写。

### Fixed

- F09：召回服务不可达、HTTP 错误或载荷非法等明确操作失败，由公共 API 传播为非零 `exit_status` 与非空 `stderr`，MCP 外层给出 `ok=false` / `isError=true`，既有审计记为 `ok=false, outcome=error`；召回客户端未分类异常（如解码/协议异常）在公共 API 内以 `recall_client_failure_*` 失败关闭，不再上抛给 CLI 对端，审计经 `handle()` 的 journal 写入路径实测。合法领域否定（计划不满足派遣规则、决策 deny/abstain）保持正常诊断，不被转成工具错误；输入/契约错误（非法候选、未知 role_key、未知扩展）按操作失败传播，不以“合法否定”豁免。
- F16：旧 `shiguan.query` 复用 `entries_query` 的既有元数据白名单投影，只返回白名单字段；匹配排序与 `_api_result` envelope 形状不变。
- F18：`court status` 严格拒绝未知参数、`--limit`/`--view` 缺值、非整数 `--limit` 与非法 `--view`；`court status --help` 输出静态帮助且不访问状态后端；`compact`/`limit` 正例保持不变。

### Validation boundary

- 本版仅源码与隔离回归：`check_court_mcp_server.py`（99 项）、`check_read_only_contract.py`、`check_unified_cli.py` 的 registry/inventory/parity/court-status 四项、`check_catalog.py`、`check_court_result_semantics.py`，以及本次新引入依赖侧的 `check_court_dispatch_hierarchy.py`、`check_court_office_assignment_binding.py`、`check_court_office_bootstrap.py` 与 `git diff --check` 实际通过。
- 决策契约的模型效果、真实宿主接续与缓存增益均未测量，投影内 `verification` 明确为 `model_effect=NOT_RUN`、`real_host=NOT_RUN`、`cache=NOT_RUN`；不以 mock 证明 Laya 或任何决策器质量。
- F09 故障对照为 mock，未连接真实外部召回服务；F16、决策与职责用例均为隔离夹具，未读取真实 pending/private 正文。
- 未部署网关、未训练或下载模型、未重写执行器、未安装或替换本机 runtime、未发布/push/tag/PR；本条目为开发中候选，不是发布验收。

## beta1.2.1 - 2026-10-16 (candidate; SOURCE accepted)

### Candidate scope

- 本版实施 F07/F08：superCC 聚合使用真实动作结果，保留部分成功；Windows cmd 入口保留真实外部退出码与参数。
- 本版实施派遣收益判断、同问题有限复用与安全上下文换新。沿用当前 budget、P00、owner/lease 与生命周期，不增加调度器或独立账册。
- 修复知识图谱旧快照迟到覆盖、Windows 共享锁实际串行、召回 engine 首次并发构建与暖缓存模型初始化竞争。图谱复用完整事务锁，召回发布一致快照并协调模型初始化；首次史馆 seed 复用原子写入，以严格不覆盖方式发布完整内容，保留暖启动并行和已有用户配置。
- 仅吸收未发布 beta1.2.0-hotfix-v1 的兼容修复内容。最终版本为 beta1.2.1、ZIP 为 decretum-matrix-beta1.2.1.zip、公开 npm 为 1.2.1-beta.0；不以旧 hotfix 名称发布。本版 native V1 reader 修复已在接续源码中。

### Fixed

- Codex 配置的共享读取器识别原生 agents.max_concurrent_threads_per_session 与当前 V1 缺省。原生容量按子线程计数，32 child 对应总 33；不套用旧 V2 的总线程减一规则。
- 官署配置报告消费同一 contract 的容量事实，避免再次只从旧表取值。原生配置所在的有效层沿现有 layer 选择机制识别。
- 同一官署重复续办时，读取器使用已有上级工作单事件关联当前真实调用，避免历史未消费调用造成错误歧义。同一事件下多动作仍拒绝；消费前重验当前事件与原动作，防止同值新工作单套用旧回执。公共请求格式、原回放账册和旧 adapter 保留。
- 保留旧 V1/V2、serial、原 renderer 的合法混合输出及非法配置拒绝。配置 writer、用户配置、控制器、模型与服务未修改。

### Validation boundary

- 原 beta1.2.0 已通过同提交线上六项 CI 并发布 GitHub/npm。本机事务在旧配置读取器报 protocol_mode_unresolved 后完整回滚，原 COMMITTED 安装恢复；本条修复由该实际失败触发。
- 本版限定源码及隔离回归已获独立接受，包含原32并发、真实进程初始化窗口和缓存解码保护。最终 SOURCE 总门、候选、线上 CI、正式发布、本机安装与真实 native/UI 分别留证；不复用旧候选接受。
- 并发复现均使用隔离目录或内存 fake backend；不证明真实史馆曾损坏。公共 MCP 的同步 stdio 仍逐个处理请求，慢召回会延迟同进程后续请求；本版不增加异步调度框架。
- 原 beta1.2.0 标签、附件与公开 npm 版本保持不变。beta1.2.1 的正式出口须先取得最终提交的 CI 六任务通过；未执行的宿主与安装项明确保留其边界。

## beta1.2.0 - 2026-10-14 (candidate; SOURCE accepted)

### Changed

- Native 宿主名称消费已准入的职责名；缺省名称使用完整 ASCII 业务路径，不能无损表示时给现有职责名的恢复动作。名称生产、捕获和 start 同源，内部 dispatch/attempt/agent identity 继续留在机器证据中。旧实例按已捕获目标合法复用。
- 宿主接收简明业务差遣。预载后的当前职责继续执行，删除活动链中的预填 acceptance JSON 和等待任务；普通回奏从业务 summary/status/evidence/next 投影，完整 P00/请求/回执留在现有技术记录中。
- 简明差遣的证据指针绑定实际 semantic-receipt history 和 admission event。当前请求构建内复用已验证事实，I/O 与 mutation 前的必要复验保持。
- 生产运行根从 COMMITTED 安装 binding 选择，移除安装 marker 不全时退回源码的路径；MCP 启动核对自身根属于有效安装。源码归属函数和显式隔离 fixture 保留原用途。

### Fixed

- P00 持久化消费者复用既有 schema 常量，拒绝未知、空和非文本 schema；checkpoint/verify 与输入端对齐，缺字段沿用原拒绝原因，合法胶囊继续 DISPATCHABLE。
- 结构化结果完成及恢复比较同一目标的 task_id 与 plan_ref。显式空计划引用保留，历史缺字段才取实际签发计划；错误结果沿原隔离/终态重试路径处理。原关联 checker 补齐真实目标字段。
- 首次 MenxiaReview 在原转移写边界核对门下 actor、owner 与非空交接证据；恢复已接受的门下暂停阶段保持门下 owner，并复用原事件/暂停证据，不前置最终 assessment 或新增持久字段。

### Validation boundary

- 本版优先派遣/回奏与安装根工作包、F04/F05/F06 已通过本地 SOURCE 出口和独立门下审查。runtime、lifecycle、显式 SOURCE completion 24 项及关联 checker 7/7 实际通过；安装候选、真实 native/UI 与正式全流转未由此证明。
- 完整 semantic 入口 T08 在本批 before/current 同条件下均失败；独立 stage3 的 charter_sha256 漂移继续保留。未宣称全部套件全绿或扩大修复这些既有条目。
- 当前实际安装仍为 beta1.1.9 / generation 27 / COMMITTED；源码开发、安装投影和实际宿主运行分别记录。本轮未替换安装、重启已有 MCP 服务、推进 root accepted version 或发布。
- 当前安装必需投影材料与 14 官署配置存在并同步；独立 archive_checkpoint.py 的本日额外修改保留为差异，不以“补齐”覆盖其他写者的行为。

## beta1.1.9 - 2026-10-09 (candidate)

### Fixed

- 完成事务恢复先核对当前 tasks/events 前后像。外部代次漂移时保留账本与 marker 并报告冲突；普通业务写入在既有 runtime lock 内先恢复所有 completion marker，再写入下一任务。
- 同 HOME 安装的 preflight、投影、验收与补偿共用既有跨进程锁；获取锁前复用 binding 祖先安全检查，并拒绝锁文件自身的 symlink/junction。`write=False` 的安装及 update planner 直接走已有只读规划，不创建空 HOME 锁文件。
- watchdog 命令列表、元组与字符串走真实解析和精确路径检查。生产 PID record 绑定系统创建时间，停止前同时比对 PID、完整命令及该时间；缺失或不匹配时保留 record。确认退出或明确已不存在才清记录，权限/查询失败不能作为死亡证据。
- 复用现有 capture 生产者；utilization 回填失败保留 warning。台账清除恒空的 receipt/request/result digest 透传位，沿用既有 request reference。

### Validation boundary

- 隔离故障注入、并发安装、合法退出正例及 Windows 创建时间只读样本已验证。没有启动或停止真实 daemon，没有访问主机 private pending 正文；本轮本地验证不等于生产事故、断电恢复或完整宿主运行验收。
- 账本已写入而下一 phase marker 未成功落盘的两个窄窗口仍 fail-closed：保留当前账本与旧 marker，拒绝新业务写入，需要人工恢复。本版没有扩大自动恢复框架。
- Windows 保留 GetProcessTimes 返回的 64-bit FILETIME，单位为 100 ns；这不是实际时钟分辨率保证。Linux 比对 boot_id 与内核 starttime clock ticks；其他无法取得可靠创建标记的 POSIX 主机仅 watchdog fail-closed，不改变其他 service 的发现行为。
- stage3 `KeyError: charter_sha256` 保留既有基线归因并归 TASK-023。CI 定义和门禁没有改动；CI 的 `CI_SCOPE_PASSED` 仍明确 `native_host=NOT_RUN`、`full_acceptance=false`。
- 本条目为 GitHub 与本机 private candidate 的版本目标。提交、打包、安装和 GitHub 发布各需实际证据；npm beta1.1.8 快照保持，本轮未执行 npm publish。

## beta1.1.8 - 2026-10-06 (candidate)

### Fixed

- 修复两处 HEAD 级 result-recovery schema 漂移：handoff 目标绑定字段集由 22 键对齐权威 24 键（补 `case_ref`/`plan_ref`，`write_set_sha256` 改回 `write_set`），recovery receipt 键 `evidence_ref` 改为 `evidence_sha256`。修复前经 `_validate_target_binding` 与 `_validate_recovery_receipt` 的 review、handoff、consume 路径均不可校验。
- `_target_binding_from_record` 在 record 缺 `case_ref`/`plan_ref` 时回退到 task 侧构造：`case_ref` 要求非空 `court_code`（格式 `^[A-Z0-9]+-\d{8}-[0-9A-Z]+-[A-Z0-9]{4}$`）与正整数 `charter_revision`，`plan_ref` 取 `zhongshu_plan.revision` 且须为正整数；历史或非常规结构 fail-closed，错误码可读。
- 修复 heartbeat 状态回退：降级为 `starting` 的条件收敛为「无 legacy PASSED 且 `preload_phase` 序表 order == 0」，已推进（`IMPLICIT_AFTER_CAPTURE` / `LEGACY_ACK_RECORDED` / `COMPLETED_IMPLICIT`）的 record 不再降级，避免 reuse 候选被挤出白名单而退化为 spawn。
- `agent_heartbeat` / `agent_report` 回填缺失的 `native_host_context_utilization`（复用 capture 侧生产者，rollout 不可观测时不写入，reuse 门禁保持 fail-closed）。

### Changed

- ACK 轻量替代（P1–P5）：按用户 2026-10-05 口径放开 8 处 ACK 门禁（preload ack 硬门、`_native_bridge_caller_guard`、identity context、followup/reuse 判定、plan producer、agent_report、agent_finish、completion_source 与 handoff），ACK 仅保留 legacy 记录与诊断用途；followup 证据集合移除 `send_input`，只计唤醒型载体 `followup_task`（C1）。
- 入口预载预算 `ENTRY_PRELOAD_BUDGET_BYTES` 由 20480 调整为 20992 字节（+512 B，+2.5%），用于容纳业务块；`ORDINARY_NATIVE_REQUIRED_HEADROOM_BYTES` 保持 768 字节。
- 版本由 beta1.1.7 推进到 beta1.1.8。

### Validation boundary

- 未整体放宽校验：层级（hierarchy gate / edge class）、scope 与 write_set 同一性、容量事实、身份与终态校验，以及 `exact_preload_contract_gate` 的路径 / case_ref / profile / dossier / skill 同一性均保留。
- F22、F23 真实验收仍为 PARTIAL：离线证据只覆盖工作树进程内断言与子检查退出码，缺真实宿主的 trace / rollout 证据；`check_stage3_recovery_chain` 与 `check_semantic_continuity` 为 HEAD 预存在红灯。
- 本条目是开发候选，不证明 GitHub Release、npm 渠道更新、活动安装或三宿主安装验收；真实宿主 heartbeat 分支未复验。

## beta1.1.7 - 2026-09-30 (candidate)

### Fixed

- 安装投影已写入后，绑定生成、前像保存、绑定落盘或回执写入失败时，复用既有备份恢复投影和旧绑定；任一恢复失败明确返回 `RECOVERY_REQUIRED`，保留恢复路径，不能伪称 `ROLLED_BACK`。
- 安装回执复用原有原子 JSON 写入器，避免普通写入异常留下截断回执。
- 精简 Python 环境保留 `metadata` 映射，不再把 `author/version` 误判为顶层字段；拒绝重复键、错误缩进、空描述及非法 metadata，接受有界 `compatibility`。复杂 YAML 仍需 PyYAML。
- 本地 npm 候选继承安装专用文件，烟测改从包内 `bin/install-runtime.py` 启动，不能借用源码树补全安装负载。

### Validation boundary

- 新增 13 项隔离文件系统回归，接入三平台现有安装门禁；候选烟测增加缺安装专用负载的拒绝用例。
- 本条目是开发候选，不证明 GitHub Release、npm 渠道更新、活动安装或原生官署宿主验收。普通进程内异常恢复不等于断电恢复或并发安装串行化。

## beta1.1.6-hotfix-v1 - 2026-09-30

### Fixed

- 发布形态 npm 包缺少安装负载成员（12 项里只有 7 项），在无源码检出的主机上 `install` 直接失败。
- 发布包未携带候选回执、`decretumMatrix` 未声明 `candidateReceipt`，驱动无法从包身份派生 installation binding。
- 打包白名单 `expectedPackFiles` 与运行时资产列表不同源，候选回执被判为清单外文件。

### Added

- 新增「包内 installer-only」类别：source-only checker 只随包分发，不进入运行时载荷。

## beta1.1.6 - 2026-09-30

### Added

- 已发布产物自带安装驱动：发布 ZIP 以 `install_source` 载荷交付 `bin/install-runtime.py`、`install_current_agent_copy.py`、`install_projection_renderer.py` 与 `fix_decretum_matrix.py`，无需源码检出即可完成安装。
- 启动器在没有有效 installation binding 时给出可执行的安装入口；任意真实子命令仍 fail-closed。

### Fixed

- 包校验按 ZIP 内嵌清单声明的 `payload_kind` 判定载荷类型：`install_source` 不再被误判为开发源码，消除发布门禁把安装驱动当作「缺失的仓库专属文件」的假失败。
- 安装守卫：拒绝用 `publication: FORBIDDEN` 的本地候选替换已发布 npm 身份。

### Changed

- 版本由 beta1.1.5 推进到 beta1.1.6。
## beta1.1.5 - 2026-09-28

### Fixed

- 史馆守护/服务日志新增上限与轮转：新增 `scripts/shiguan_service_log.py`（8 MiB 上限、单份 `.1` 归档、独立 `"<path>.lock"`、轮转降级不阻断服务启动），并接入 `ensure_shiguan_autosync.py`、`ensure_shiguan_service_daemon.py`、`ensure_shiguan_web.py` 三处 stdout 重定向。历史事故：`court-shiguan-autosync.log` 曾达 31.3 GB。
  **范围与限界（beta1.1.5 三省会审结论）**：上限在每次服务启动 / `ensure_*` 调用时生效；长驻守护在**单次存活期内**的写入尚不受上限约束，降级动作亦无运行期遥测落点。运行期封顶、降级可观测（`<log>.rotation.json`）、以及 `ROTATED_INPLACE` 截断后可能出现的旧偏移空洞，均列为下一阶段差遣项，不得据本版宣称该故障已根治。
- 守护进程持有日志句柄致 `os.replace` 失败时，改为原地回收（保留 256 KiB 尾部到 `.1` 后截断 live 文件），并以 `ROTATED_INPLACE` / `ROTATION_BLOCKED` 显式区分，不再静默降级为 `SKIPPED_LOCKED`。
- 新增独立校验 `scripts/checks/check_shiguan_service_log_bounds.py`（`SHIGUAN_LOG_BOUNDS=PASS`），含 live-handle 回退断言与反向对照。

### Changed

- 版本由 beta1.1.4 推进到 beta1.1.5。

## beta1.1.4 - 2026-09-20

### Fixed

- 当前 Codex 宿主按实时 capability 传递精确官署角色和用户显式 model/effort；未指定字段保持继承或宿主默认，followup 不重复发送 spawn override。
- 横向消息在用户未禁止时默认直投 canonical target；只有宿主不可达或无法形成 delivery/read-ack 证据时才降级为太子中转。
- 官署启动、上级 ACK 与正式派遣要求已提交诏令和同一预载材料链，避免中途中断后把半完成状态当成可继续执行。
- Windows CRLF checkout 不再挤占预载预算：四份必读 UTF-8 文本按逻辑换行计量，无效文本 fail-closed；20 KiB 与 768-byte 门槛不变。

### Changed

- NIUbash 保持可选兼容，不成为 Windows、PowerShell 或现有工作流的安装前提。
- 最终安装收据绑定同一候选 ZIP、提交、artifact、installation 和 transaction；GitHub 发布、本机资产与安装态分别由远端回读和安装回执证明。
- 为容纳本版版本化说明与发布元数据，便携源码 byte 上限从 9,590,000 有界调整为 9,593,000；文件数和所有模块行限不变。

## beta1.1.3 - 2026-09-12

### Fixed

- 当前 Codex 宿主适配改为 capability-driven：`agent_type` 只从已准入官署派生并由 child session metadata/receipt 复核；未选择 model/effort 时继续继承，create/revise 的 `current_user_explicit` model-only、effort-only 或 pair 才能经可见宿主字段下沉。字段可见性只描述 schema，未选字段仍不进入 invocation。正式 receipt 同时绑定 admission 原始授权和 parent/child `turn_context`；effort-only 证明 model 继承，model-only 则省略 effort 并记录当前宿主实际默认值，不误称父级继承或用户选择。followup 只复用已证明选择，不重复发送 spawn override；空白模型名不构成显式选择。
- `court-normal-startup.md` 进入 manifest、admission、fastpath、native message/trace、child acceptance、正式 ACK、state/event/receipt 与 20 KiB 预算同一链；普通三省六部另保留 768-byte 动态余量，旧 v1 ACK 缺新证据时保持可重试 pending。
- NIUbash 仅增加可选的窄 literal-`cat` trace 兼容与 business-before-preload 检测；PowerShell 主路径保留，包装器只信任当前 fallback 路径，不安装或强依赖 NIUbash。
- 横向 message/evidence/state/heartbeat 在无最新用户明确禁令时默认投递真实 canonical target；仅宿主不可达或无法留存 delivery/read-ack 证据链时才降级 root/太子 transport relay，且不改变 dispatch、wake、reassign、approval 或直属上级权限。
- 候选安装在外部投影验收后生成最终 `INSTALLED` receipt：复用候选 receipt 校验的同一 ZIP 摘要，并把提交、artifact、build、installation 与 transaction 来源提升为 release gate 可直接消费的顶层字段；中间 `PENDING_VALIDATION` receipt 继续保留，不再被误作最终验收证据。
- 本版维护：官署启动回执提供后续上级确认请求，复用本次 manifest、模型路由与宿主引用；公开 JSON 确认入口处理可选默认值并结构化拒绝错误类型。身份路径、真实子署证据和终态保护保持严格。
- 本版维护：标准案件只有已提交的 decree-open 才能进入正式派遣；复用案件绑定校验，保留中断后的原样创建重放及暂停／取消。
- 普通任务创建、状态转换、心跳、计划评审和官署生命周期共用任务／事件事务；异常与进程中断可回滚重试，冲突时保留现场。新增路径不计算文件摘要。
- 多实例测试迁移到已有 case_ref 契约，恢复 29 项正反例；缺失／畸形引用得到明确拒绝。
- 召回结果携带实际排序分数；同名发布检查重跑使用独立日志目录，保留先前证据。
- 启动复用已准入预算；过期预留不再占写集；预载确认允许附加说明。取消默认 8 次／600 秒截止，保留显式执行预算和资源约束。

### Changed

- 当前宿主能力不再由历史 Codex 0.144.1 或 `hide_spawn_agent_metadata` 配置单独推定；配置检查明确标注 config-only，native request/capture 使用当前工具 schema capability。内部 `task_name` 保持路由身份，禁止以通用 `set_thread_title` 修补官署身份。
- 便携源码实测 9,589,322 bytes / 509 files；为容纳宿主调用、turn-context/receipt、启动顺序、安装 receipt 交接及危险语法正反例，将 byte 上限有界调整为 9,590,000，并仅将 intake source/check 行限调整为 620/730。文件数及其余模块行限不变。
- 复用预载预算与派遣结构规则，保持授权、可信预载和独立测试边界。
- 公共 API 按需加载后端；court open 帮助以现有启动说明为唯一正文，保留兼容导出与标题。
- 有限事件查询从尾部按需读取，完整历史查询逐行解析；不新增索引或缓存服务。
- 接入已有 CONTEXT、文档／交接／决策索引与工程配置。源码预算从 9,300,000 调整为 9,340,000 字节，容纳恢复逻辑及真实 CLI 发现的接口断点回归；文件数和模块行数上限不变。
- 本条记录本地开发候选；源码验证、候选包、活动安装、宿主验收与外部发布分别记录。

## beta1.1.2 - 2026-09-08

### Added

- 新增已存在全局 npm 包的显式替换安装路径；默认仍 fail-closed 拒绝覆盖，只有调用方明确选择替换时才移动旧包并安装候选包。
- 全局 npm 替换备份清单使用相对 npm prefix / 备份根的路径字段，根 shim 只做快照记录，绝对路径仅保留为当次宿主证据。

### Fixed

- 安装投影清理会依据当前源码清单处理 repository-only/source-only 的精确残留文件，并继续保留未知用户文件和目录型私有数据。

### Changed

- 将本地版本标记统一至 `beta1.1.2`，同步 VERSION、SKILL 元数据、README 当前说明、发布记录、SBOM、插件与 GitHub release metadata。
- 保留 beta1.1.1 及更早历史条目；根 `package.json` 继续保持 version-neutral 的 `0.0.0-private`。
- beta1.1.2 的候选构建、安装、tag、GitHub Release、npm 发布和活动安装分别由独立回执或远端回读证明；本条目不替代这些证据。

### Docs

- 说明文档改为说明书式：README 增加「安装 / 快速开始 / 功能大模块 / 接口：CLI 与 MCP / 版本 / 许可」六个编号章节，并给出五根投影、升级回滚与安装后验证口径。
- 新增离线 Wiki 页面 `docs/wiki/Modules.md`（七个功能大模块用途）与 `docs/wiki/CLI-and-MCP.md`（CLI 命令面与 13 个 MCP 只读工具矩阵），并同步 `Home.md`、`_Sidebar.md`、`docs/wiki/README.md` 与 `check-sync.ps1` 的页面清单。
- 重写 `docs/wiki/Installation.md` 为三步快速安装加完整口径；扩充 `Usage.md` 与 `Troubleshooting.md`（新增 CLI 入口、`source_checkout_required`、MCP 可见性与参数错误章节）；修复 `Release-Notes.md` 的重复 H1。
- 文档改版不改变运行时、命令面、MCP 工具集、状态机或发布门禁；相关能力声明仍以对应回执为准。

## beta1.0.9 - 2026-09-02

### Changed

- 语义纠正（不过拟合）：明确 **太子受旨定性**（Taizi intake：意图初判、历史线索初判、
  建立结果章程）在三省会审**之前**由太子完成；问题拆解（decomposition）归属**中书省**
  拟旨阶段，太子不代中书拆解；`court semantic checkpoint/verify` 的
  VERIFIED/DISPATCHABLE 仅为三省会审的 P00 **语义门禁**，不构成中书/门下/尚书官署被
  派遣或履职的证据；需要三省官署回奏时与六部同规则（`agent-admit` + host-native
  spawn/reuse/wake，或显式 `serial_inline`），否则如实记录 `runtime_degraded`/`PARTIAL`。
 仅文档/帮助层落地，未新增状态机、命令或门禁（SKILL.md、`court open` 帮助、
  `court_runtime` docstring）。

## beta1.0.8 - 2026-08-31

### Added

- Added the domain ledger API (`scripts/domain_ledger_api.py`): 领域化史馆/记忆与能力索引账册
  Create/Read/Update，Update 追加不可变 revision，每次成功操作独立 Git commit。
- MCP 与统一 CLI / 主动 CLI 共用 public/domain API，MCP 返回 Agent 友好 JSON envelope；
  最终 12 工具矩阵（check_court_mcp_server 58 探针全绿），现代 `2026-07-28` 与 legacy
  `2025-11-25` 双协议兼容探针。
- 统一编号只调用统一生成器/权威 receipt：会话开始分配、结诏复用（check_court_code_session_numbering）。
- 谱系分类版本化并带最小验证集与 evidence margin 防过拟合（content_lineage_parts 9 项合同字段
  含 positive_evidence/negative_evidence/candidates 与 conflict 状态）。
- IKU 候选/修复（`scripts/iku_candidates.py`）：只读发现先行、`--dry-run` 零字节变化、幂等与回滚。
- 结诏自动冲突/过期检查（`scripts/closeout_conflict_scan.py`）：确定性冲突脚本化降级或替代并告知用户。
- 史馆 leaves/full-record 指针与完整上下文文件路径索引（check_shiguan_full_record_index），
  保留原版实录结构与十四行 compact memorial。
- GBrain 记忆治理：召回 leaves/full-record 与 full-record 索引。
- Codex host proof（`agent_runtime_probe.py` host_proof 六字段，null-safe）与模型路由绑定
  （`route_office_model_with_host_proof`：APPLIED/INHERIT/FAILED+degraded 不伪报）以及
  fresh-session worker 回读证明（`verify_worker_session_override`）。

### Fixed

- `check_read_only_contract` 修复为零文件系统副作用（E2：惰性初始化，不创建 home/AppData 目录）。
- `serve_shiguan_tree` 目录穿越回归（E4：`id="..\..\evil"` 拒绝；36 项 static + live 全绿）。
- 版本锚点统一并重绑定：release-manifest / SBOM / VERSION / CHANGELOG / README / wiki 同步
  beta1.0.8；source-final 与 install-host-closeout 收据绑定当前 HEAD。

# Changelog

## beta1.0.7 - 2026-08-26

### Added

- Added the read-only stdio MCP transport with `2026-07-28` as the primary
  protocol and `2025-11-25` as the compatibility path.
- Derived the MCP allowlist, schemas, command identity, and read-only/dry-run
  flags from the same public registry used by the CLI.
- Added `scripts/migrate_legacy_skill_locator.py` as a dedicated plan/apply/
  rollback entrypoint for migrating old physical `court-capability-router`
  skill locators to the canonical `decretum-matrix` root while preserving a
  compatibility alias and rollback receipt.

### Fixed

- Made active-copy installation render and verify the 14 native Codex role
  files after syncing profiles, dossiers, and `SKILL.md`; stale preload hashes
  now fail the post-install gate.
- Made repository and npm checks work from a network git mirror with an exact
  per-command `safe.directory`, without changing global Git configuration.
- Bound the blank-agent loading procedure directly in `SKILL.md`, covering the
  load entry, hard gates, authority/behavior split, CLI/Agent/reference triad,
  dispatch hierarchy, shared Shiguan index, and closeout.
- Clarified the canonical identity boundary: current skill, package, install
  root, archive root, and invocation are `decretum-matrix` /
  `$decretum-matrix`; `court-capability-router` remains legacy-only as a
  compatibility locator or protected Shiguan namespace.
- Guarded identity checks against older release-note wording that could make
  `court-capability-router/` look like the current ZIP internal root.
- Rebound active Hermes/superCC skill paths and generated office capability
  records to canonical `decretum-matrix`; the old name remains legacy-only for
  explicit locator migration and Shiguan namespace compatibility.
- Withdrew the incompatible Codex lifecycle and Git-hook implementation from
  the shipped beta1.0.7 surface; the optional plugin metadata carries no hooks.

## beta1.0.6 - 2026-08-01

### Added

- Bound native runtime identity, entrypoint selection, and host lifecycle evidence to the accepted request path.
- Added real Shangshu-to-ministry dispatch/reuse coverage and lineage taxonomy review gates for confidence, ties, negation, and unknown inputs.
- Added a source-only post-install hash checker for the five governed roots plus explicitly authorized Qoder projection.

### Fixed

- Kept release/install checkers outside the installed runtime surface and blocked static or dynamic checker coupling from startup code.
- Made active-copy synchronization preflight every target before writes and recognize only declared canonical junction aliases.

## beta1.0.5 - 2026-07-23

### Added

- Reissued the npm carrier as `1.0.5-beta.0` on the `beta` dist-tag.
- Kept first-install `zellij` and `squad` bootstrap plus the open-source acknowledgements on the
  install receipt.
- Refreshed macOS and Linux install-path and dependency selection in the new carrier while keeping the installed
  surface free of post-install hash checkers.

## beta1.0.4-hotfix-v1 - 2026-07-22

### Fixed

- Restored `references/benchmarks/cft0808-edict.yaml` to the release ZIP, npm
  carrier, and all five installation projections as a frozen reference.
- The installer makes that reference read-only after each sync and temporarily
  unfreezes it only to apply a later release replacement.
- The frozen reference remains outside runtime loading and does not restore any
  post-install hash-validation behavior.
- Replaced stale hierarchy-receipt hash references with the existing manifest
  path provenance, restoring the fast startup and admission paths without
  reintroducing runtime hash checks.
- Retired nine source-only Shiguan service and checker compatibility adapters
  from the public CLI surface.
- Updated superCC profile/dossier regression evidence to use declared paths and
  identity bindings instead of obsolete profile or dossier digest fields.
- Kept archive closeout verification on its objective receipt id, path, lineage,
  and closeout identity; it no longer expects retired receipt or archive digests.
- Replaced Windows-only installation wording with Windows/macOS/Linux path
  matrices and platform-specific Hermes/tool roots.
- First npm install now installs or reuses the superCC `zellij` and `squad`
  dependencies, records upstream acknowledgements and links, and keeps that
  pre-activation dependency verification out of the installed startup surface.

### Release identity

- Product/tag/artifact version: `beta1.0.4-hotfix-v1`.
- npm version: `1.0.4-beta.0.hotfix.1` on the `beta` dist-tag.
- `beta1.0.4` and `1.0.4-beta.0` remain immutable predecessor evidence.

## beta1.0.4 - 2026-07-22

### Fixed

- Restored short no-write closeout as a real `结诏` path: even compact probes now
  carry `史馆实录` and `记忆裁定`, with a lightweight archive checkpoint when
  the host can write.
- Restored the opening choice surface to authority plus explanation, with a
  separate `serial/parallel` selector that can be driven from keyboard or mouse
  in the supported client surfaces.
- Kept the installed runtime surface narrow and removed the old active-copy
  hash-check gate from release manifests and install-facing guidance.
- Accepted an already-migrated shared Shiguan topology when legacy locators are
  junctions to the canonical root, so Hermes closeout can generate `court_code`
  and `ancient_lineage` instead of reporting missing cutover evidence.
- Blank-host npm installation now accepts only structural ZIP checks at runtime;
  any future temporary bootstrap validator must be removed before activation, and
  the installed skill keeps no release manifest or release-validation helper.

### Release identity

- Product/tag/artifact version: `beta1.0.4`.
- npm version: `1.0.4-beta.0` on the `beta` dist-tag.
- Published as the `beta1.0.4` prerelease with its matching branch, tag, assets,
  and npm package on the `beta` dist-tag.

## beta1.0.3 - 2026-07-21

### Fixed

- Kept the established progressive court flow while removing blanket startup
  probes for Git, Shiguan services, pending imports, YOLO, capability refresh,
  portable bootstrap, install, and release tooling.
- Reframed `court open --fast` as optional pre-dispatch preparation. It no
  longer selects every ministry by default or reports packet/admission checks as
  physical child dispatch.
- Kept the Three Departments flow intact and moved Six Ministry selection to
  Shangshu's result-driven, bounded subset after the Taizi reply.

### Release identity

- Product/tag/artifact version: `beta1.0.3`.
- npm version: `1.0.3-beta.0` on the `beta` dist-tag.
- This branch is a local candidate; publication requires separate authorization.

## beta1.0.2 - 2026-07-21

### Changed

- Reframed Decretum Matrix as an edict-centered multi-agent collaboration
  skill whose default formal path is Three Departments and Six Ministries, with
  scene-appropriate routing for casual chat, light tasks, formal tasks,
  corrections, continuations, and explicit closeout.
- Preserved beta0.5.9 capabilities and explicit later additions while
  separating ordinary skill runtime from project-level release, install, legal,
  manifest, and package gates.
- Restored Shiguan base memory as the normal record/query layer, kept GBrain as
  a consolidation/organization layer, and kept Shiguan Git Federation as an
  explicit management function.
- Tightened authority/behavior wording so `approval|autonomous|super` remain
  authorization boundaries and `serial|parallel` remain execution modes.
- Repaired external-CWD CLI behavior so user relative paths are resolved from
  the caller directory while project check/release commands still run from the
  code root.

### Release identity

- Product/tag/artifact version: `beta1.0.2`.
- npm version: `1.0.2-beta.0` on the `beta` dist-tag.
- Remote publication status is proven only by later remote rereads.

## beta1.0.1 - 2026-07-20

### Fixed

- Made `approval|autonomous|super` authority independent from
  `serial|parallel` behavior across native and superCC execution receipts.
- Split native and superCC startup, imports, task stores, dossiers, transport,
  admission, and lifecycle; only neutral office configuration hashes are shared.
- Repaired the semantic-context producer/consumer boundary so an invalid
  authority revision fails closed with zero dispatch and no manual bypass.
- Resolved and cached a skill/MCP/plugin/CLI/script capability snapshot before
  Three Departments deliberation without spawning libu-hr for a read.
- Kept warm court-open p50 inside the accepted 10% regression budget while
  preserving one-process startup and the 20 KiB preload ceiling.

### Release identity

- Product/tag/artifact version: `beta1.0.1`.
- npm version: `1.0.1-beta.0` on the `beta` dist-tag.

## beta1.0.0-hotfix-v2 - 2026-07-20

### Fixed

- Forced the packaged Python launcher to reconfigure stdout/stderr as UTF-8,
  preventing Windows GBK `npm postinstall` from failing while printing a
  structured receipt containing replacement characters.
- Added a behavioral GBK stream regression to the unified CLI gate so the
  launcher must encode `U+FFFD` as UTF-8 rather than relying on host code pages.

### Release boundary

- Product/tag/artifact version: `beta1.0.0-hotfix-v2`.
- npm version: `1.0.0-beta.0.hotfix.2` on the existing `beta` dist-tag.
- Published `hotfix-v1` remains immutable evidence and is superseded rather
  than overwritten.

## beta1.0.0-hotfix-v1 - 2026-07-20

### Fixed

- Decoupled ordinary super parallelism from the explicit superCC runtime at the
  carrier layer. Shared standing profiles remain single-source, while ordinary
  Codex roles resolve only `agents/office-dossiers` and explicit visible carriers
  resolve only `agents/supercc-dossiers`.
- Removed superCC validation and topology fields from the ordinary runtime probe,
  so the ordinary path no longer imports, probes, or reports the visible runtime.
- Made `decretum-matrix shiguan archive-checkpoint` return a UTF-8 structured
  receipt with archive/receipt hashes and exact closeout identity lines.
- Rejected model-allocated decree identifiers and lineages: a fourteen-line
  closeout now requires the current CLI archive receipt, otherwise a non-closeout
  response family must be used.
- Re-compacted the root skill without relaxing the 20 KiB preload ceiling;
  maximum role preload is 20,173 bytes and measured cold/warm p50 improvements
  remain 88.60%/99.33%.

### Release boundary

- Product/tag/artifact version: `beta1.0.0-hotfix-v1`.
- npm version: `1.0.0-beta.0.hotfix.1`, preserving the existing
  `1.0.0-beta.0` package as immutable registry evidence.
- Publication, tag, assets, installation, and Latest status are asserted only by
  the final hotfix receipts.

## beta1.0.0 - 2026-07-19

### Added

- Added a local-only shared Shiguan Git management hub with an explicit tracking
  allowlist, independent Codex/Claude Code/Hermes native memory repositories,
  reciprocal managed links, stable registry entries, and paired commit receipts.
- Added authorized blank-host bootstrap for canonical Codex, Claude Code, and
  Hermes memory roots while keeping probe mode read-only.
- Added concise GitHub release metadata as a mandatory source gate and restored
  the packaged brand icon to the repository README.

### Changed

- Aligned VERSION, SBOM, release manifest inputs, package artifacts, npm
  candidate identity, and release-facing documentation to beta1.0.0.
- Added a governance-neutral framework contract, shared Shiguan GBrain recall,
  and a default official 三省六部 adapter backed by the existing hierarchy.
- Added one non-default direct-review reference implementation to validate
  replacement without adding runtime, evidence, or memory authorities.
- Added a four-dimension request-understanding gate with a 95 sufficiency
  threshold, one-question clarification, bounded options, and clear-request
  direct execution.
- Activated the single final-stage branch from the accepted beta0.5.13 baseline
  and jumped directly to beta1.0.0 without creating an intermediate beta0.5.x
  release branch or another worktree.
- Extended GBrain recall with path-private Git provenance while preserving
  advisory authority, current-decree precedence, and cross-governance ordering.

### Fixed

- Closed the deferred shared-Shiguan managed-Git and native-memory reciprocal
  link gap without reading pending bodies or introducing a remote/service/DB.
- Fixed non-ASCII Shiguan filenames being misclassified by Git quoted-path output.
- Fixed empty native-memory glob pathspecs and same-transaction recovery for an
  initialized repository that had not yet created its first commit.

### Release boundary

- The original beta1.0.0 tag, GitHub assets, and npm `1.0.0-beta.0` package are
  published baseline evidence. This coverage revision does not claim to have
  replaced them until a new candidate/install/publication receipt closes.
- All 43 candidate source steps now have passing evidence, including concise
  release metadata, Shiguan Git federation, governance, privacy, and measured
  CLI performance. Live install and publication remain separately gated.
- GitHub release bodies were shortened and beta1.0.0 was marked Latest without
  changing the existing tag or five release assets.

## beta0.5.13 - 2026-07-19

### Added

- Added the `decretum-matrix` npm executable and lazy unified CLI registry while
  retaining verified compatibility adapters for existing entrypoints.
- Added single-process `court open --fast`, structured result attribution, and
  deterministic cold/warm performance gates.
- Added managed-file install backups plus explicit rollback for direct atomic
  overwrite updates.
- Added a bounded npm `postinstall` that verifies the embedded release ZIP,
  installs the canonical `.agents` runtime, creates or atomically migrates the
  physical Shiguan root, and emits durable rollback receipts.

### Changed

- Compacted root skill and role preloads to stay below 20 KiB while resolving
  detailed behavior through direct governing references.
- Expanded release gates to cover unified CLI, fast-open, result semantics, and
  measured performance; source audit steps now isolate temporary Git indexes.
- Aligned VERSION, SBOM, package, payload, artifact, and npm candidate identity
  to beta0.5.13.

### Fixed

- Removed the V2/legacy agent-type protocol conflict at the CLI boundary.
- Kept protected Shiguan record, index, evidence, and data paths outside install
  reads and writes while retaining managed-file backup and rollback coverage.
- Added the current `release-manifest.json` to every managed skill projection so
  installed VERSION, identity, payload index, and release identity converge.
- Made successful legacy skill-directory migrations explicitly rollbackable,
  including the zero-file-delta case, and reject canonical Shiguan links or
  dual physical roots before mutation.
- Bound autosync sidecars to the generated pending filename and timezone-aware
  import timestamp without reading pending bodies.
- Restored discovery of public legacy court commands in unified top-level help.
- Corrected remaining current-product naming, canonical package-root, bytecode,
  fixture-index, and release-builder contract drift.

External push, tag, GitHub Release, npm publication, assets, and final host
installation remain receipt-gated and are not asserted by this source entry.

## beta0.5.12 - 2026-07-18

### Added

- Added versioned offline Wiki pages for installation, usage, governance,
  architecture, troubleshooting, and release notes, plus a read-only
  online/offline consistency checker.

### Changed

- Aligned VERSION, SBOM, package, manifest, artifact, and npm candidate identity
  to beta0.5.12.
- Reduced README to the product, shortest install command, shortest invocation,
  and documentation entry points.
- Converged shared Shiguan and Obsidian paths on the canonical
  `.agents/court-shiguan/decretum-matrix/references` root.

### Fixed

- Restored protected Shiguan anchors and legacy semantic bootstrap recovery.
- Fixed host-memory/child-trace gates and package synthetic-secret fixtures.
- Fixed stale host skill locators and repair holds that blocked native
  `$decretum-matrix` discovery after the install-directory migration.

External tag, GitHub Release, npm publication, assets, and online Wiki remain
receipt-gated and are not asserted by this source entry.

## beta0.5.11 — 2026-07-17

### Added
- RB1 added atomic admission around the shared hierarchy/profile gate, rejects zero-mutation denials without state writes, and binds v2 lease/preload evidence to an append-only admission event anchor.
- RB2 added the normal `superCC` shared delivery preflight, identity ACK, `preload_pending -> delivery success`, `ENTER_DISPATCH` P00 context, and an atomic delivery/state chain with correction-gap coverage.
- Added formal closeout identifier validation: `SCGSDYJM-20260606-1Z-DAAA` is the positive decree-code example, and lineage is exactly `史馆总纪·朝制志·官署门·三省六部纲·回复格式目·结诏标识条·内容谱系诏`; `CCR`, `Phase`, `RB`, task ids, and workflow paths are rejected as lineage.
- Added the bounded source split for dispatch contract, delivery, admission contract, and autosync projection modules, plus a live source-state focused checker.

### Changed
- The current display identity is exactly `Decretum Matrix（诏令矩阵）`; `诏令矩阵` is explanatory only, while machine/package/invocation remain `decretum-matrix` / `$decretum-matrix`.
- Shiguan Web/autosync uses atomic state transitions, a filesystem preserve-only primary channel, optional non-blocking REST, and asynchronous refresh requests for an existing daemon.
- Expanded the release policy to 42 manifest steps: 37 source, 4 installation, and 1 conditional runtime step; candidate pre-install selects 36 source steps and normal post-install selects 5.
- Historical compatibility note: the canonical physical install authority is
  `skills/decretum-matrix`; current release builders use `decretum-matrix/` as
  the archive root, while legacy install locators must resolve to the same
  authority.
- The beta0.5.11 release source tree measures 273 portable files / 6,138,661 bytes against the unchanged ceiling of 275 files / 6,200,000 bytes.

### Fixed
- Aligned the intervention baseline with production caller/direct-superior edges, bounded child ownership/write scopes, serial no-mutation behavior, canonical preloads, and the 16-slot tree cap.
- Closed admission-to-start and `superCC` delivery TOCTOU gaps before any persistent state transition.
- Repaired Shiguan WebUI autosync controls, busy-state handling, local-only errors, daemon freshness, and preserve-only refresh transitions.

### npm backfill and release boundaries
- The public GitHub Packages `beta` dist-tag currently resolves to the immutable `0.5.10-beta.0` release-assets carrier. It has no dependencies or lifecycle scripts and does not modify skill directories.
- `0.5.11-beta.0` npm publication is `NOT_RUN`; after release, the dist-tag and online install must be verified before that state changes. Any required authentication is limited to `read:packages` through process-scoped `NODE_AUTH_TOKEN` and a temporary npmrc, with no token persistence.
- `pending_body_access=NO`; no pending body was opened, hashed, moved, deleted, or marked seen.
- `beta0.5.10` remains immutable historical release/lineage evidence.
- Candidate, installation, tag, push, GitHub Release, npm publication, and asset success require their own later receipts and are not asserted here.

## beta0.5.10 — 2026-07-16

### Added

- Added the canonical Decretum Matrix（诏令矩阵） identity, `decretum-matrix`
  skill/package name, `$decretum-matrix` invocation, and role-prefixed ordinary
  office dossier/preload contracts.
- Added body-bound semantic continuity, P00 bounded dispatch/resume packets,
  idempotent decree/closeout operation receipts, office-carrier lifecycle
  checks, capability recruitment, and current-tool install projection tests.
- Added `AGPL-3.0-only` community licensing, separate commercial-license
  notice, DCO + CLA governance, trademark policy, authorship metadata, and
  explicit upstream MIT provenance.

### Changed

- Renamed the local repository, managed worktree namespace, release artifacts,
  documentation, SBOM, and release manifest to `decretum-matrix`; the protected
  `court-capability-router` install/archive/Shiguan locators remain explicit
  compatibility surfaces.
- Updated the release artifact contract to
  `decretum-matrix-beta0.5.10.zip`; `court-capability-router/` is retained only
  as a protected legacy install/archive/Shiguan locator namespace, not as the
  current package archive root.
- Decoupled the Decretum Matrix kernel from any named Superpowers methodology;
  optional workflow skills remain ordinary bounded tool invocations.

### Fixed

- Closed semantic-binding fixture drift, ministry authority overreach,
  preload-source reachability, Windows 8.3 temporary-root false positives,
  stage validation without Git metadata, portable bytecode ordering, and
  deterministic package privacy regressions.

### Release and compatibility notes

- `beta0.5.9` remains an immutable historical Apache-2.0 release. Its grants are
  not withdrawn; the AGPL cutover applies to the new `beta0.5.10` community
  release.
- The `cft0808/edict` MIT notice and fixed commit provenance remain independent
  and complete. Zero whole-file blob matches are not represented as zero
  influence or zero borrowing.
- This entry records the release payload and local acceptance. Remote
  publication is proven only by its external tag, release and asset receipts;
  repository text alone never claims those actions succeeded.
- Tagless candidates now use a reusable, no-clobber commit directory with an
  external candidate receipt. Final release attestation remains annotated-tag-only.
- Final promotion requires the exact accepted candidate SHA-256 and rejects a
  mismatch before creating the final version directory.

## beta0.5.9 — 2026-07-12

### Added

- Imported `COURT-DYNMSG-BUDGET-V1-20260712`: dispatch-message budget floor 6000, allocation quantum 1000, and ceiling 12000.
- Added Apache-2.0 project licensing, `NOTICE`, contributor/provenance rules, security and privacy policies, an SPDX 2.3 SBOM, and the complete upstream MIT notice for `cft0808/edict` commit `14a207557719c046af0f993a7bff1cc5a5015b33`.
- Added a strict v2 payload manifest, legal gate, capability-index gate, package regression gate, and immutable artifact-builder gate.
- Added exclusive final release directories containing the ZIP, SHA256 sidecar, source/tag/tree attestation, release notes, and SBOM.

### Changed

- Resolved capability-index checks through the shared Shiguan root instead of a stale skill-local catalog.
- Made ZIP output byte-reproducible with stored entries, a fixed timestamp and mode, UTF-8 path ordering, stable source reads, and no-clobber publication.
- Made Shiguan Web services loopback-only by default. LAN binding now requires explicit `--host 0.0.0.0`; non-loopback peers require HTTPS, reject redirects and embedded credentials, and never forward bearer tokens to another origin.
- Classified the strict superCC runtime truth check as conditional runtime evidence. Ordinary `super` release checks report `NOT_APPLICABLE` with reason `runtime_not_selected` when runtime checks are not selected.

### Fixed

- Rejected malformed release manifests without uncaught exceptions and detected missing, extra, reordered, or hash-drifted package payloads.
- Closed quoted-JSON secret-redaction gaps and documented that `.shiguan-key` obfuscation is not encryption.
- Hardened source copying and package publication against symlink/reparse traversal, source replacement races, late competing outputs, and accidental overwrite.

### Release and compatibility notes

- `beta0.5.8`, its tag, and every historical artifact remain immutable; this release neither overwrites nor deletes them.
- The package embeds no Git remote, GitHub account, access token, credential helper state, or authenticated publication configuration.
- Physical host child-thread reclamation remains unverified and is not claimed fixed in this release.
- Apache-2.0 applies only to material the contributors have the right to license. Publication must stop if ownership, copied material, trademarks, privacy consent, or third-party provenance is unresolved.

## beta0.5.8 — 2026-07-11

### Changed

- Standardized production configuration on Multi-Agent V2 with 16 whole-tree slots, including the root, and maximum depth 4.
- Clarified that the Six Ministries are non-visible and silent until bounded Shangshu dispatch.

### Fixed

- Removed legacy `[agents].max_threads` from recommended V2 configuration.
- Corrected package documentation: `plan-archives` and `memory-decisions`, including placeholder READMEs, are not ZIP contents.
- Replaced the fail-open package denylist with a case-insensitive, fail-closed portable path policy.
- Rejected unknown directories, symlink/junction/reparse entries, nested archives, Zip Slip paths, duplicate/case-colliding members, binary payloads and compression bombs.
- Promoted historical/generated-runtime zero budgets from warnings to release hard failures.
- Removed a secret-like test fixture false positive while preserving the original transaction test.

### Added

- Added `VERSION`, `RELEASE-LOG.md`, root `release-manifest.json`, an external SHA256 sidecar and Git-tree-to-ZIP verification.
- Added 20 package privacy regression tests.

### Privacy

- This release contains no personal Shiguan records, plan archives, memory decisions, raw logs, sessions, credentials, Obsidian secrets, peer/import/runtime state, backups or host-local generated indexes.
