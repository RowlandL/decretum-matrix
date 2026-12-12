# 诏令矩阵修复与完善计划（2026-10-03 · 详细版 · 总纲）

状态：详细规划稿（先审再建：审查通过后为每个版本生成独立计划）
权威依据：`D:\project\_diag\decretum-dispatch-incident-20261003\consolidated-review.md`（2026-10-03，最终版）
参考（不采信结论）：`D:\project\_diag\decretum-beta117-full-review-20261003\claude-records\`（Claude 历史记录）
范围：修复最终版的 27 项发现（F01–F27）+ 增强线十条（已获授权），按连续版本号分布；**子智能体派遣链锁定 beta1.1.8**。每版验收通过后执行发布与 CI 验证（见 26.1）；不含现用安装替换。


> **2026-11-01 计划修订（PLANNED_UNVERIFIED）**：新增[分层记忆、统一决策入口与 Rust / Node 演进计划](2026-11-01-memory-decision-gateway-roadmap.md)。本次只更新计划和来源说明，不实施、不训练、不安装、不发布；后续实施依当时授权。需求与计划承载基线为 beta1.2.1 源码，以下 2026-10-03 基线与执行记录保留历史语境，不代表根接受版本或本机现状。

> **同日职责增补（PLANNED_UNVERIFIED）**：[以唐制史实为基线、适应现代智能体的职责与名称解耦计划](2026-11-01-office-duties-and-name-decoupling-plan.md)。复用既有profile/dossier和身份包设计，中书统一结构化任务骨架，名称不改变职责或工作方式。分散进入9个后续版本，不实施、不发布。

> **2026-12-13 路线修订（PLANNED_UNVERIFIED）**：后续重构的目标语言改为 C++ 或 Node，不再采用 Python 或 Rust，详见 §26.5。本次只增补计划，不实施、不安装、不发布；2026-10-03 与 2026-11-01 的历史语境保留不改。beta1.2.7 仍聚焦 F17 前言解析一致性。

## 一、基线与边界

| 项 | 值 |
| --- | --- |
| 源码基线 | `release/beta1.1.7` @ `6bcd51076fdaad57d82dcfe4d1dd0cc0e5119199` |
| 审查工作树 | `D:\project\worktrees\decretum-matrix\beta117-review-20260930`（工作区干净；任务状态 ready） |
| 事故现场安装 | `beta1.1.6-hotfix-v1`，source `58b332b13b338ebce313fb838fb0bb805f46d578` |
| 根接受版本 | `workspace.yaml` = `beta1.1.6-hotfix-v1`（不下调、不擅动） |
| 116hotfix/117 相同模块 | runtime、native bridge、native host dispatch、plan artifacts、fast open（F23–F26 两版同存；仅此五模块文本相同，不等于整包相同） |

执行边界（全局，所有版本适用）：

1. 发布按版本执行（用户 2026-10-03 指令）：每个版本在**本版验收通过后**执行发布流程——推送到 GitHub、GitHub Release + npm 包发布、并以既有 GitHub Actions CI 验证；**CI 验证内容默认不改动**（不放宽门禁、不为过审修改检查集合），仅在 CI 验证确实不可行时提出调整并记录理由；**§26.0 授权的机制替换 / 预算放宽所引起的检查与文档变更按 §26.1 豁免条执行**（不属于"为过审放宽"）。未验收的中间态不发布、不推送、不打 tag。
2. 不替换用户现用安装；不改根工作区接受版本；不修 checkout-version drift（除非另立授权）。
3. 不新增哈希校验类脚本（工作区硬禁令）；复用既有摘要与回执机制，否则先报告。
4. 不改写历史 refs/tag；不动 xiuxian 业务源码与 Root 独占 HANDOFF；仅本仓库内工作。
5. 每任务单仓单分支，经 repo-control / 既有 worktree 流程；保持 root 与 child 索引在交接点无暂存改动。
6. 判定纪律：区分 request / admission / delivery / read / started / report / accepted。`exit 0`、`P00 DISPATCHABLE`、`ready`、`ACK PASSED`、环境健康均不等于业务完成。

## 二、版本路线图（连续编号 · 一版一主题）

编号规则：**连续递进、不跳号**；一版一主题；前一版出口达成才启动下一版；某版内容合并或推迟时后续顺延占号。

| 版本 | 主题 | 条目 | 类型 | 状态 | 独立计划 | 2026-11-01 增补（计划） |
| --- | --- | --- | --- | --- | --- | --- |
| **beta1.1.8** | 子智能体派遣链 | F22–F26 | 修复 | **★锁定（必含）** | [beta1.1.8.md](2026-10-03-remediation/beta1.1.8.md) | — |
| beta1.1.9 | 数据与进程边界 | F01、F02、F03 | 修复（P1 清零） | 计划内 | [beta1.1.9.md](2026-10-03-remediation/beta1.1.9.md) | — |
| beta1.2.0 | 语义与计划绑定 | F04、F05、F06 | 修复 | 计划内 | [beta1.2.0.md](2026-10-03-remediation/beta1.2.0.md) | — |
| beta1.2.1 | superCC 事实回执 | F07、F08 | 修复 | 计划内 | [beta1.2.1.md](2026-10-03-remediation/beta1.2.1.md) | — |
| beta1.2.2 | 公共接口与审计 | F09、F16、F18 | 修复 | 计划内 | [beta1.2.2.md](2026-10-03-remediation/beta1.2.2.md) | 统一决策契约与宿主回退；职责与统一任务结构契约 |
| beta1.2.3 | 安装入口与锁生命周期 | F10、F12 | 修复 | **开发已完成**（本地提交 `adf50f9356feb613be135b74d04f3f422700e6fb`，29 文件；未发布） | [beta1.2.3.md](2026-10-03-remediation/beta1.2.3.md) | — |
| beta1.2.4 | 安装恢复语义与首装说明 | F11、F21 | 修复 | 计划内 | [beta1.2.4.md](2026-10-03-remediation/beta1.2.4.md) | — |
| beta1.2.5 | 常驻日志维护 | F13 | 修复 | 源码检查通过；外部发布以回执为准 | [beta1.2.5.md](2026-10-03-remediation/beta1.2.5.md) | — |
| beta1.2.6 | 召回刷新与 LAN 下载 | F14、F15 | 修复 | 源码检查通过；外部发布以回执为准 | [beta1.2.6.md](2026-10-03-remediation/beta1.2.6.md) | 条件召回与追加式记忆仍为计划 |
| beta1.2.7 | 前言解析一致性 | F17 | 修复 | 源码检查通过；外部发布以回执为准 | [beta1.2.7.md](2026-10-03-remediation/beta1.2.7.md) | — |
| beta1.2.8 | 门禁与夹具隔离 | F19、F20 | 修复 | 计划内 | [beta1.2.8.md](2026-10-03-remediation/beta1.2.8.md) | 决策、回退与缓存契约门禁；职责和名称置换门禁 |
| beta1.2.9 | 归档回执契约 | F27 | 修复 | 计划内 | [beta1.2.9.md](2026-10-03-remediation/beta1.2.9.md) | 分层投影与Laya记忆决策建议；职责与名称的历史记录 |
| beta1.3.0 | 运行期日志封顶与可观测性 | 增强 E1 | 增强 | **已授权** | [beta1.3.0.md](2026-10-03-remediation/beta1.3.0.md) | 记忆生命周期shadow与成本观测 |
| beta1.3.1 | superCC 依赖治理与验收 | 增强 E2 | 增强 | **已授权** | [beta1.3.1.md](2026-10-03-remediation/beta1.3.1.md) | 统一入口与广泛语义分配试点；史实分工的智能体协作试点 |
| beta1.3.2 | 安装互斥与断电恢复 | 增强 E3 | 增强 | **已授权** | [beta1.3.2.md](2026-10-03-remediation/beta1.3.2.md) | 记忆投影与未来原生后端的恢复边界 |
| beta1.3.3 | 测试入口与端到端试点 | 增强 E4 | 增强 | **已授权** | [beta1.3.3.md](2026-10-03-remediation/beta1.3.3.md) | 决策到执行、记忆追加的全链E2E；跨宿主职责与命名E2E |
| beta1.3.4 | 文档批次 | 增强 E5 | 增强 | **已授权** | [beta1.3.4.md](2026-10-03-remediation/beta1.3.4.md) | 路由、记忆保留与追加上下文说明；逐官职责与现代工作手册 |
| beta1.3.5 | 入口依赖与去 PyYAML 评估 | 增强 E6 | 增强 | **已授权** | [beta1.3.5.md](2026-10-03-remediation/beta1.3.5.md) | Node快路选点与依赖边界评估；2026-12-13 修订：目标语言改为 C++ / Node（PLANNED_UNVERIFIED，见 §26.5） |
| beta1.3.6 | Rust / Node 网关与只读模块等价试点 | 增强 E7 | 增强 | **已授权** | [beta1.3.6.md](2026-10-03-remediation/beta1.3.6.md) | Rust/Node网关与原生模块等价试点；职责与提示投影的跨语言等价；2026-12-13 修订：目标语言改为 C++ / Node（PLANNED_UNVERIFIED，见 §26.5） |
| beta1.3.7 | 治理收益度量 | 增强 E8 | 增强 | **已授权** | [beta1.3.7.md](2026-10-03-remediation/beta1.3.7.md) | 分决策位置的质量与净收益 |
| beta1.3.8 | Web UI 与插件机制评估 | 增强 E9 | 增强 | **已授权** | [beta1.3.8.md](2026-10-03-remediation/beta1.3.8.md) | 可替换决策插件与只读可观测界面；名称skin与受控职责扩展 |
| beta1.3.9 | 标准化与 v1.0.0 准备 | 增强 E10 | 增强 | **已授权** | [beta1.3.9.md](2026-10-03-remediation/beta1.3.9.md) | 稳定契约与后续原生化晋级材料；职责、动态任务结构与名称兼容晋级 |
| v1.0.0 | 生态扩展（预发布转正式） | — | 里程碑 | 远期（需验收后决策） | — | — |

说明：增强线（1.3.0–1.3.9）经用户 2026-10-03 授权纳入执行范围；其边界声明（各节）仍有效——"授权"不等于取消边界。修复线覆盖最终版全部 27 项发现。

分级与排期：报告统计 4 项 P1（F01、F02、F03、F22）、22 项 P2、1 项 P3（F21）。本计划基本遵循报告优先分组，三处偏移并说明理由：① F11（报告"统一绑定与结果事实"组）与同文件、同安装链的 F21（P3）合并入 1.2.4，便于一次验收"恢复语义 + 首装说明"；② F18（报告"交付和常驻路径"组）与 F09/F16 同属公共接口面，并入 1.2.2 统一验收；③ F27（报告"让报告表达实际执行"方向）排在修复线末版 1.2.9，因其依赖结诏消费链、与归档实务同轮验收。各版条目级别在独立计划中逐条标注。

已定项（2026-10-03）：分支 `release/beta1.1.8`、工作树 `beta118-remediation-20261003`（repo-control 创建）、发布策略 = 每版验收后发布（见 26.1）。

## 三、文档地图与交叉引用约定

**文档地图**

| 文档 | 路径（相对仓库根） | 状态 |
| --- | --- | --- |
| 总纲（本文） | `docs/plans/2026-10-03-decretum-matrix-remediation-plan.md` | 已建（本轮修订后生效） |
| 2026-11-01 增补计划 | `docs/plans/2026-11-01-memory-decision-gateway-roadmap.md` | PLANNED_UNVERIFIED |
| 记忆与网关一手来源 | `docs/research/2026-11-01-memory-decision-gateway-sources.md` | 文档/源码研究，未作部署实测 |
| 职责与名称解耦增补 | `docs/plans/2026-11-01-office-duties-and-name-decoupling-plan.md` | PLANNED_UNVERIFIED，史实与现代映射分开 |
| 各版本独立计划 | `docs/plans/2026-10-03-remediation/<version>.md`（22 份：`beta1.1.8.md` … `beta1.3.9.md`） | 已建（22 份） |
| 本地工单 | 本仓库工作树内 `.scratch/<feature-slug>/spec.md` + `issues/NN-<slug>.md`（本地工单区，不经 VCS 跟踪；可达性校验只验文件存在） | 建独立计划时同步 |
| 权威报告（仓库外只读） | `D:\project\_diag\decretum-dispatch-incident-20261003\consolidated-review.md` | 只读引用（不复制入仓库） |
| 外部锚点：beta1.1.7 | 上游已封版候选（无独立计划；源码基线见第一节） | 锚点 |
| 外部锚点：v1.0.0 | 远期里程碑（无独立计划；进入条件见 beta1.3.9） | 锚点 |

**交叉引用规则（每份独立计划必须满足）**

1. **顶部导航块**（固定六行，所有独立计划一致）：
   ```
   > 总纲：[2026-10-03 修复与完善计划（总纲）](../2026-10-03-decretum-matrix-remediation-plan.md)
   > 上一版：<相邻版本计划链接 或 "beta1.1.7（外部锚点·无独立计划）">｜下一版：<相邻版本计划链接 或 "v1.0.0（外部锚点·无独立计划）">
   > 依赖：<依赖版本计划链接清单，或"无">｜被依赖：<反向引用的版本清单，或"无">
   > 工单：<本版工单链接清单（见第二十八节映射表），或"待建"/"无">
   > 权威依据：consolidated-review.md（仓库外只读，绝对路径见本文档地图；该类引用不参与仓库内链接校验）
   > 条目：<F 编号清单 或 增强项编号>
   ```

   （模板示例路径以独立计划所在目录为基准；总纲自身的相对基准为 `docs/plans/`。）

2. **链式互引**：相邻版本双向引用（1.1.8 ↔ 1.1.9 ↔ … ↔ 1.3.9）；beta1.1.7 与 v1.0.0 为**外部锚点**（无独立计划），首末版导航按其锚点文案填写，不产生计划链接。
3. **依赖互引**：所有前置和反向引用以各版当前导航块为准。2026-11-01 新增依赖见[增补矩阵](2026-11-01-memory-decision-gateway-roadmap.md#7-分版本交付与新增依赖)，须双向同步；相邻版本链接不自动构成新的依赖。
4. **总纲回指**：总纲第二节表格的"独立计划"列在建好后替换为真实链接（去掉"待建"）。
5. **工单互引**：每个工单头部引用其所属版本计划；版本计划的"工单"行按第二十八节映射表列出对应工单链接（一对多：一个版本可含多张工单）。
6. **证据互引**：执行记录的失败对照样本以相对路径链接进对应版本计划；不跨仓库复制原件；仓库外证据（如 `_diag`、事件原始回执）以绝对路径标注为"仓库外只读"。

7. **方向传播**：§26.0（编排优先 / 体积预算 / ACK 轻量替代）为**跨版本约束**——各版本计划与工单在涉及门禁、预算、ACK 时须引用并遵循；新建文档默认继承。

**生成流程**：本总纲经审查（已完成一轮独立审查，结论与修订见文末附录）→ 逐版生成独立计划（含六行导航块）→ 建配套工单 → 总纲回填链接（校验：无"待建"残留、仓库内每条引用可达；`.scratch` 与仓库外引用按第 1/6 条例外处理）。

---

# 第一部分：修复线（1.1.8 – 1.2.9）

## 四、beta1.1.8 · 子智能体派遣链

> 独立计划：[beta1.1.8.md](2026-10-03-remediation/beta1.1.8.md)｜上一版：beta1.1.7（外部锚点·无独立计划）｜下一版：beta1.1.9
> 依赖：无｜被依赖：无

**版本目标**：让"预载成功"真正转化为业务执行——一项真实有界任务从真实入口走完 admit → native-request → host-native spawn → capture → start → **首个业务读取与结果提交** → 上级接受（预载完成改隐式判定；ACK 不再是必需环节，见 §26.0）。这是最终版 F22 的链路级修复，也是用户锁定的第一优先。

**修复顺序**：F24 → F25 → F26 → F23 → F22（先局部生产者/消费者断点，后链路收口）。

### 4.1 F24 — fast-open 实例编号与生命周期不兼容（P2）

- 问题：`court open --fast` 默认产物生成 `role#<12hex>`（真实样例 `zhongshu#4defa014347b`），消费者只接受 `role#四位非零数字` 或既有 `role-...`；admission 只查非空，未在 spawn 前拦截。
- 位置：`scripts/commands/court_open_fastpath.py:937`（生产）；`scripts/court_runtime.py:1589`（消费）。
- 修复：fast-open 复用既有合法编号 helper；生成包在准入/spawn 前调用同一消费校验；保留历史编号与既有合法格式。
- 验收：
  - [ ] 真实 fast-open 默认产物可直接被 admit → spawn 消费（无需人工改 id）
  - [ ] 正例 `#0001`、`role-12hex`、`role-b4` 通过；负例 `#12hex`、`#z1`、`#b2` 拒绝
  - [ ] 生产者与消费者使用同一夹具来源（不得各手写）

### 4.2 F25 — 只读空写集被传输层扩成读范围（P2）

- 问题：`write_set=[]` 被 `write_set or read_scope` 回填成读集合；底层 builder 又要求非空写列表，实际输出 `[SKILL.md]`，产生误导子智能体的宿主消息。
- 位置：`scripts/court_runtime.py:10316`–`10335`；`scripts/court_native_host_dispatch.py:110`、`248`。
- 修复：区分"字段缺失"与"字段明确为空"；在既有 contract 中表达合法只读任务；不得用读范围填写作集、不得删除写集绑定。
- 验收：
  - [ ] 空只读任务在 admission、native request、host message、office record 四处一致为空
  - [ ] 非空写任务正常；缺失字段负例按契约处理
  - [ ] 无"只读任务生成 `[SKILL.md]` 写提示"的路径

### 4.3 F26 — 公共 native selector 静默丢弃错误层级模型请求（P2）

- 问题：顶层 `model_request` 经 Namespace 投影后未知键消失，返回成功却不带 override；strict normalizer 本应报 `native_request_fields_invalid`。
- 位置：`scripts/court_runtime.py:12262`（Namespace）→ `10128`（四项身份投影）。
- 修复：公共边界先严格校验 raw keys，再做 Namespace 投影；保留"模型仅在正确 case-bound 层级选择"的约束。
- 验收：
  - [ ] 正确继承、合法显式选择均通过
  - [ ] 错误层级、未知参数被显式拒绝并提示正确字段
  - [ ] 无静默 PASS 路径

### 4.4 F23 — canonical 子智能体无法生成正式续派（P2）

- 问题：对既有 `native_host_identity_kind=canonical_agent_path` 的 target，续派构造器直接返回 `native_bridge:canonical_followup_issuer_unavailable`；宿主自有 `followup_task` 不能替代 Matrix capture/receipt 续派。
- 位置：`scripts/court_runtime.py:10347`；相关 `scripts/commands/court_native_bridge.py:241`–`282`。
- 修复：补齐 canonical target 的合法 host invocation / capture producer，接入既有 case、instance、直接上级、租约与 scope 校验；明确区分 fresh start 与已接纳 followup；禁止伪造 UUID、放宽身份校验或连续重 spawn 代替复用。
- 验收：
  - [ ] 真实当前宿主完成一次有界复用对照（含真实 host dispatch 与状态写入）
  - [ ] fresh start 与 followup 路径可区分
  - [ ] 失败的复用给出可执行诊断（而非通用拒绝）

### 4.5 F22 — 预载成功未转成实际业务（P1，链路收口）

- 问题（时间线）：三署 b4 ACK 均 PASSED/running，但差遣仍绑定 `Preload`、只读空写集；ACK 后使用不触发 idle 子智能体新 turn 的 `send_message`；另建业务 admission 返回 `allowed=false/runtime_capacity_exhausted`；首轮 90 分 58 秒无 A1–A7 业务成果。
- 根因：调用适配（trigger/压缩/唤醒工具）+ F23–F26 实现断点 + 测试与提示未约束"预载→第一项业务"整体路径。
- 修复：
  1. 初次 admission 即绑定真实有界业务 assignment / read_scope / write_set / expected result，预载作为其前置阶段；已有 Preload 差遣不得默默获得新写权限，业务变化走显式续派/范围更新。
  2. 业务 relay 由正确直接上级以可唤醒宿主的工具（`followup_task`）承载；**不要求 ACK / `preload_status` 作为前置**（用户 2026-10-05：ACK 限制优先废除，轻量替代见专项设计）。
  3. 容量拒绝或不支持续派时保留证据、给出下一步并停止无界重 spawn；不得移除安全、层级、身份与写集门禁换取表面进度（**ACK 前置除外**——按用户 2026-10-05 决策废除，见 §26.0）。
- 验收：
  - [ ] 真实有界任务读到首个业务文件并产生可核验结果，上级完成接受
  - [ ] 覆盖 child 已 idle、只读空写集、容量不足、业务范围变化四类场景
  - [ ] 正例与拒绝例均不重复初始化、不误报已执行

### 4.6 版本出口与证据

- [ ] 上述五项验收全部达成；六项原始失败对照（`#12hex` 拒绝、空写集回填、错误层级静默 PASS、canonical 续派拒绝、容量拒绝、`send_message` 排队不唤醒）全部转为受控结果并保留原始样本。
- 证据：真实宿主调用回执（host call / child trace）、CLI 输出、隔离回归记录；bootstrap 文案按 **ACK 轻量替代口径**同步（不再要求材料顺序 / 读取格式子集 / commentary JSON acceptance 契约；见专项设计）。
- 依赖：真实宿主环境；无前置版本。
- 风险：链路级验收无法纯离线完成；如宿主不可用，明确标 PARTIAL 并保留待验项。

## 五、beta1.1.9 · 数据与进程边界

> 独立计划：[beta1.1.9.md](2026-10-03-remediation/beta1.1.9.md)｜上一版：beta1.1.8｜下一版：beta1.2.0
> 依赖：无（可在 1.1.8 期间准备）｜被依赖：beta1.2.3（F02 锁范围）

**版本目标**：三类 P1 边界在并发/异常注入下不再互相破坏——恢复不删除后续合法任务、补偿不覆盖他人成功投影、停止进程前核验身份。

| ID | 问题 | 位置 | 修复 | 验收 |
| --- | --- | --- | --- | --- |
| F01 | 完成事务恢复覆盖后续合法任务 | `scripts/court_runtime.py:4454`、4470 附近 | 恢复前复用前/后像与代次冲突校验；不属本 marker 范围时保留当前数据与 marker 并报告冲突；写入门禁与未恢复 pair 一致 | TASK_WRITTEN / EVENT_WRITTEN 两场景 + 正常恢复控制；不得删除后续 case B 数据 |
| F02 | 并发安装补偿覆盖另一项成功投影 | `scripts/install_current_agent_copy.py:2888`、1929 附近 | 按实际 HOME/目标在 preflight、投影、验收、补偿全程复用既有跨进程锁；恢复核验代次 | 临时 HOME A/B 并发对照；B 的 INSTALLED 不被 A 补偿清除 |
| F03 | watchdog 按 PID 停止进程，未核目标身份 | `scripts/services/supercc_watchdog.py:235` | 复用既有精确进程检查；身份不符拒绝停止并保留记录；匹配后有限等待确认退出才清记录/标 PASSED | 陈旧 PID、不相干命令合成记录仍被拒 |

**版本出口**：三项各有失败注入对照与修复后对照；正常恢复/合法并发/合法退出正例不受影响；未引入新事务/锁框架。
**证据**：repro 脚本与 JSON。

## 六、beta1.2.0 · 语义与计划绑定

> 独立计划：[beta1.2.0.md](2026-10-03-remediation/beta1.2.0.md)｜上一版：beta1.1.9｜下一版：beta1.2.1
> 依赖：无｜被依赖：无

**版本目标**：P00 持久化、结果封套、复核职责三类绑定校验对齐——"写了什么"与"该写什么"必须一致。

| ID | 问题 | 位置 | 修复 |
| --- | --- | --- | --- |
| F04 | P00 持久化绑定漏验 capsule.schema | `scripts/court_semantic_continuity.py:493` | 复用既有 schema/shape 规范；同一负例覆盖输入、持久化、checkpoint/verify |
| F05 | result envelope 的 task_id / plan_ref 未与目标绑定比较 | `scripts/court_semantic_continuity.py:2065` | 补任务/受 admission 或 current plan 约束的相等校验 |
| F06 | 非门下 actor 可把标准 case 写为 MenxiaReview | `scripts/court_runtime.py:7395` | 约束复核阶段接受者、owner 与门下证据；保持合法门下与暂停/恢复 |

**版本出口**：四项绑定（schema、task、plan、复核职责）均有负例；合法门下与合法结果路径不受影响。

## 七、beta1.2.1 · superCC 事实回执

> 独立计划：[beta1.2.1.md](2026-10-03-remediation/beta1.2.1.md)｜上一版：beta1.2.0｜下一版：beta1.2.2
> 依赖：无｜被依赖：beta1.3.1（superCC 治理引用本版回执语义）

**版本目标**：superCC 的成功/失败报告以真实动作结果为准，不以环境健康或静默推断代替。

| ID | 问题 | 位置 | 修复 |
| --- | --- | --- | --- |
| F07 | 用环境健康替代动作结果；closeout-silence 把发送失败当已静默 | `scripts/commands/ensure_supercc_court.py:3700`、`4428` | 从真实动作结果生成成功与副作用记录；保留部分成功 |
| F08 | Windows `supercc-squad.cmd` 把真实退出 17 变 0 | `scripts/supercc-squad.cmd:9`、15、21 | 调整读取退出码时机；保持参数转发 |

**版本出口**：成功/失败/部分成功三类回执可从真实动作结果生成；cmd 与 Python wrapper 退出码语义一致。

## 八、beta1.2.2 · 公共接口与审计

> 独立计划：[beta1.2.2.md](2026-10-03-remediation/beta1.2.2.md)｜上一版：beta1.2.1｜下一版：beta1.2.3
> 依赖：无｜被依赖：[beta1.2.6](2026-10-03-remediation/beta1.2.6.md)、[beta1.2.8](2026-10-03-remediation/beta1.2.8.md)、[beta1.2.9](2026-10-03-remediation/beta1.2.9.md)、[beta1.3.1](2026-10-03-remediation/beta1.3.1.md)

**版本目标**：公共边界"失败要可见、查询要白名单、参数要严格"三条一致成立。

| ID | 问题 | 位置 | 修复 |
| --- | --- | --- | --- |
| F09 | 召回故障时 MCP 外层仍 ok=true / 审计 succeeded | `scripts/court_public_api.py:416`、`scripts/court_mcp_server.py:164` | 传播操作失败与审计状态；不把合法负结论转为工具错误 |
| F16 | 旧 `shiguan.query` 回整条 entry（含合成非元数据字段） | `scripts/court_public_api.py:68` | 复用现有 metadata 投影与白名单；保留排序/envelope |
| F18 | `court status` 忽略未知参数与缺值；help 查询访问状态后端 | `scripts/court_cli_registry.py:478` | 明确解析/拒绝未知与缺值；help 不访问状态后端；保留 compact/limit 正例 |

**版本出口**：失败时外层 `ok/isError` 与审计状态一致（操作失败被传播）；合法领域负结论样本不被转为工具错误；查询输出仅含白名单字段。

## 九、beta1.2.3 · 安装入口与锁生命周期

> 独立计划：[beta1.2.3.md](2026-10-03-remediation/beta1.2.3.md)｜上一版：beta1.2.2｜下一版：beta1.2.4
> 依赖：beta1.1.9（F02 锁范围）｜被依赖：beta1.2.4、beta1.3.2

**版本目标**：安装入口参数解析与锁生命周期不再互相干扰。

| ID | 问题 | 位置 | 修复 |
| --- | --- | --- | --- |
| F10 | 前置全局 format 参数使新装入口误走必须已有 binding 的分支 | `bin/decretum-matrix.py:386` | 按既有格式规则定位 install 组；保持合法参数排列 |
| F12 | binding O_EXCL sentinel 残留导致后续 busy | `scripts/install_current_agent_copy.py:386` | 复用既有 OS 锁释放机制；与 F02 分别验收 |

**版本出口**：参数排列正例（含前置 format）与异常退出后重入正例均通过。

**本版开发状态（2026-11-02，已本地提交，范围=本地/Windows 隔离；未发布）**：F10 安装入口定位、F12 binding 锁生命周期、R1 描述符级 safe-open（既有原语内修复）、beta1.2.2 遗留的 publisher 本地 tarball 参数与 `court_runtime` 提交路径成本，均已在 `release/beta1.2.3` 实现并带正/负例。本地提交 `adf50f9356feb613be135b74d04f3f422700e6fb`（父 `4e83c76`，tree `d7e44dcf2f2a9ebd7648cfe0d1a918b21fdfb08a`，29 文件），提交后 staged=0、子仓干净，`release/beta1.2.2` 分支与 tag 未动。原两条 300s 门禁在隔离 COMMITTED 安装上实跑通过：`check_court_agent_lifecycle` 86.68s rc0、`check_court_runtime` 135.61s rc0（上限与断言未改，证据为 canonical `gate-runs.json` 与 `gate-logs/`）。`release-manifest.json` 的 `files` 索引已由既有工具刷新为当前树（511 项，`--check` 与 `check_release_manifest` 均 exit 0）；先前“未提交/清单仍旧版”的表述已由本节取代。仍未做且不属开发缺口：真实 GitHub Packages 发布、同提交 CI、真实用户安装、native runtime admission（`NOT_ESTABLISHED` / `PARTIAL`）；POSIX 锁分支未在本机实跑。未勾选/未做项按上述范围登记，不以未发布反推为开发未完成。

## 十、beta1.2.4 · 安装恢复语义与首装说明

> 独立计划：[beta1.2.4.md](2026-10-03-remediation/beta1.2.4.md)｜上一版：beta1.2.3｜下一版：beta1.2.5
> 依赖：beta1.2.3｜被依赖：beta1.3.2、beta1.3.4（quickstart 引用首装路径）

**版本目标**：恢复语义三态与真实状态一致；首装说明可照做、可验收。

| ID | 问题 | 位置 | 修复 |
| --- | --- | --- | --- |
| F11 | 可选配置修复未恢复仍返回 ROLLED_BACK | `scripts/install_current_agent_copy.py:2551`、`2724` | 仅核验恢复后标回滚，否则 RECOVERY_REQUIRED |
| F21 | 首次安装说明缺显式投影步骤 | `README.md:28` 与 Wiki Installation | 补对应包的显式投影、参数与验收说明；不改安装策略 |

**版本出口**：ROLLED_BACK / RECOVERY_REQUIRED / INSTALLED 三态与实际一致；首装步骤在隔离环境照做通过。

## 十一、beta1.2.5 · 常驻日志维护

> 独立计划：[beta1.2.5.md](2026-10-03-remediation/beta1.2.5.md)｜上一版：beta1.2.4｜下一版：beta1.2.6
> 依赖：无｜被依赖：beta1.3.0（运行期封顶接续本版维护点）

**版本目标**：Web 异常路径长驻运行仍受既有日志上限与锚点维护约束。

| ID | 问题 | 位置 | 修复 |
| --- | --- | --- | --- |
| F13 | 异常日志长驻期间无维护（超 8 MiB 无 rotation journal） | `maintain_web_exception_log` 与 `SingleBindThreadingHTTPServer.service_actions` | 在现有 server idle hook 接既有日志锚点维护；不增线程/daemon |

**版本出口**：异常路径长驻（加速压力）触发既有维护；正常访问日志行为不变。

## 十二、beta1.2.6 · 召回刷新与 LAN 下载

> 独立计划：[beta1.2.6.md](2026-10-03-remediation/beta1.2.6.md)｜上一版：beta1.2.5｜下一版：beta1.2.7
> 依赖：[beta1.2.2](2026-10-03-remediation/beta1.2.2.md)｜被依赖：[beta1.2.8](2026-10-03-remediation/beta1.2.8.md)、[beta1.3.7](2026-10-03-remediation/beta1.3.7.md)

**版本目标**：动态索引的刷新语义明确；LAN 下载走鉴权通道且失败可见。

| ID | 问题 | 位置 | 修复 |
| --- | --- | --- | --- |
| F14 | Laya warm recall 不检查 size/mtime stamp | `training/laya-shiguan/service/shiguan_recall.py:207`、`258` | warm 查询复用已有 stamp 刷新或明确快照语义；不加 hash 机制 |
| F15 | LAN 导出下载不带 admin header，UI 误报下载中 | `web/shiguan-tree/app.js:4730`；`scripts/services/serve_shiguan_tree.py:2441` | 授权 fetch 取 Blob 再下载，保留后端鉴权 |

**版本出口**：索引更新后 warm 查询结果正确；无鉴权时下载被明确拒绝且 UI 如实提示。

## 十三、beta1.2.7 · 前言解析一致性

> 独立计划：[beta1.2.7.md](2026-10-03-remediation/beta1.2.7.md)｜上一版：beta1.2.6｜下一版：beta1.2.8
> 依赖：无｜被依赖：beta1.3.5（入口依赖与去 PyYAML 评估基线）

**版本目标**：同一前言在有无 PyYAML 的环境下判定一致。

| ID | 问题 | 位置 | 修复 |
| --- | --- | --- | --- |
| F17 | PyYAML 与精简 parser 对重复键结果相反 | `scripts/commands/quick_validate.py:50` | 两后端统一重复键规则；保持复杂 YAML 支持边界 |

**版本出口**：重复键、缩进、空描述等负例在两后端结果一致；复杂语法仍明确提示需 PyYAML。

## 十四、beta1.2.8 · 门禁与夹具隔离

> 独立计划：[beta1.2.8.md](2026-10-03-remediation/beta1.2.8.md)｜上一版：beta1.2.7｜下一版：beta1.2.9
> 依赖：[beta1.2.2](2026-10-03-remediation/beta1.2.2.md)、[beta1.2.6](2026-10-03-remediation/beta1.2.6.md)｜被依赖：[beta1.3.1](2026-10-03-remediation/beta1.3.1.md)、[beta1.3.3](2026-10-03-remediation/beta1.3.3.md)、[beta1.3.5](2026-10-03-remediation/beta1.3.5.md)、[beta1.3.6](2026-10-03-remediation/beta1.3.6.md)

**版本目标**：当前"真的红却没进 gate"的测试进入门禁；夹具不再与源环境互相污染。

| ID | 问题 | 位置 | 修复 |
| --- | --- | --- | --- |
| F19 | 完整 MCP 检查仍期待 13 工具/旧 command IDs（实际 15，73 断言 7 失败） | `scripts/checks/check_court_mcp_server.py:27`、`48` | 更新独立预期与新增工具用例，接入现有 gate/CI；保留严格断言 |
| F20 | source gate 的 alternate-index 保护与 builder 独立 Git 夹具冲突 | `scripts/commands/build_release_artifacts.py:107`、`578` | 仅隔离独立 fixture 的 Git 定位环境，保留真实 source index 视图契约 |

**版本出口**：MCP suite 接入 gate 且全绿；source 的 required_summary 绿不再掩盖整体失败；报告显式列 scope 与缺失项。

## 十五、beta1.2.9 · 归档回执契约

> 独立计划：[beta1.2.9.md](2026-10-03-remediation/beta1.2.9.md)｜上一版：beta1.2.8｜下一版：beta1.3.0
> 依赖：[beta1.2.2](2026-10-03-remediation/beta1.2.2.md)｜被依赖：[beta1.3.0](2026-10-03-remediation/beta1.3.0.md)、[beta1.3.2](2026-10-03-remediation/beta1.3.2.md)、[beta1.3.7](2026-10-03-remediation/beta1.3.7.md)、[beta1.3.9](2026-10-03-remediation/beta1.3.9.md)

**版本目标**：独立归档回执满足自身结诏契约（含两个摘要字段与完整身份），使正式结诏门禁可过。

| ID | 问题 | 位置 | 修复 |
| --- | --- | --- | --- |
| F27 | 回执缺 `receipt_sha256`/`archive_sha256` 且身份行截断 | `scripts/archive_checkpoint.py:692`、`819`；`references/sections/court-closeout-memorial-format.md:67`–`73`；`scripts/shiguan_entry_utils.py:1445`、`775`、`1821` | 明确并修复 producer/consumer 契约，复用既有摘要机制；谱系身份用合法完整内容，长 topic 另存展示 |

**版本出口**：实际公开 CLI 输出进入结诏消费器；短/长 topic、缺摘要、有效回执四类验收；缺摘要与身份截断两个子项分别验收；不手工补字段、不新增摘要工具。

---

# 第二部分：增强线（1.3.0 – 1.3.9，已授权）

来源为 Claude 记录的完善方向，经用户 2026-10-03 授权纳入执行。实现以工程实际为准；各版保留边界声明。

## 十六、beta1.3.0 · 运行期日志封顶与可观测性（E1）

> 独立计划：[beta1.3.0.md](2026-10-03-remediation/beta1.3.0.md)｜上一版：beta1.2.9｜下一版：beta1.3.1
> 依赖：[beta1.2.5](2026-10-03-remediation/beta1.2.5.md)、[beta1.2.9](2026-10-03-remediation/beta1.2.9.md)｜被依赖：[beta1.3.2](2026-10-03-remediation/beta1.3.2.md)、[beta1.3.3](2026-10-03-remediation/beta1.3.3.md)、[beta1.3.7](2026-10-03-remediation/beta1.3.7.md)

**版本目标**：在报告裁定的既有能力（两 daemon 周期维护、helper、journal 与 held-stream 重定位已存在）之上，补齐**仍未覆盖的路径**——Web 异常路径与长驻进程运行期超限的封顶与轮转记录（不依赖重启）；成果表述采用可证据化断言（"异常路径与运行期超限均有轮转记录可审计"），不使用"已根治"。

**工作包**
1. 运行期封顶：在既有服务调度点（idle hook 等）周期性检查/增量计数，超限触发轮转；复用既有 `shiguan_service_log.py` 机制与 `ROTATED_INPLACE` 路径。与 1.2.5 的分工：1.2.5 负责 Web 异常路径接入既有维护点；本版负责运行期超限封顶与 rotation 记录，不重复建设既有 daemon 周期维护。
2. `rotation.json` 降级可观测：记录轮转事件（时间、原因、前/后大小、方式、结果），可供审计。
3. 旧偏移空洞处理：`ROTATED_INPLACE` 截断后的空洞检测与提示。
4. 验证增强：扩展既有 bounds 检查覆盖运行期场景；加速压力对照（等效 24h）。

**验收**
- [ ] 长驻进程写入超限 → 运行期触发轮转，无重启
- [ ] `rotation.json` 字段完整、可审计；降级路径可见
- [ ] 空洞检测有正负例；既有启动期行为不回归
- [ ] 无新增线程/daemon（复用既有调度点）

**边界**：不改日志格式契约；不引入新守护框架；无新依赖。

## 十七、beta1.3.1 · superCC 依赖治理与验收（E2）

> 独立计划：[beta1.3.1.md](2026-10-03-remediation/beta1.3.1.md)｜上一版：beta1.3.0｜下一版：beta1.3.2
> 依赖：[beta1.2.1](2026-10-03-remediation/beta1.2.1.md)、[beta1.2.2](2026-10-03-remediation/beta1.2.2.md)、[beta1.2.8](2026-10-03-remediation/beta1.2.8.md)｜被依赖：[beta1.3.3](2026-10-03-remediation/beta1.3.3.md)、[beta1.3.4](2026-10-03-remediation/beta1.3.4.md)、[beta1.3.6](2026-10-03-remediation/beta1.3.6.md)、[beta1.3.8](2026-10-03-remediation/beta1.3.8.md)

**版本目标**：superCC 外部依赖（zellij + squad）有明确清单、检查命令与文档；"非标准环境"判定可复现。

**工作包**
1. 依赖清单：版本要求、安装方法、平台差异（Windows/WSL）。
2. 环境验收命令：复用既有检查机制，输出标准/非标准判定与缺失项。
3. 文档：superCC 环境搭建与验证路径（接既有 wiki/references，不新建平行材料）。
4. 不承诺自动安装（如需自动安装，另立评估）。

**验收**
- [ ] 无 zellij/squad 环境 → 明确"非标准环境"+ 安装指引
- [ ] 有环境 → 验收命令通过；判定可复现
- [ ] 文档步骤可照做（附照做记录）
**边界**：不做自动安装；不改 superCC runtime 语义。

## 十八、beta1.3.2 · 安装互斥与断电恢复（E3）

> 独立计划：[beta1.3.2.md](2026-10-03-remediation/beta1.3.2.md)｜上一版：beta1.3.1｜下一版：beta1.3.3
> 依赖：[beta1.2.3](2026-10-03-remediation/beta1.2.3.md)、[beta1.2.4](2026-10-03-remediation/beta1.2.4.md)、[beta1.2.9](2026-10-03-remediation/beta1.2.9.md)、[beta1.3.0](2026-10-03-remediation/beta1.3.0.md)｜被依赖：[beta1.3.3](2026-10-03-remediation/beta1.3.3.md)、[beta1.3.6](2026-10-03-remediation/beta1.3.6.md)

**版本目标**：多进程安装互斥；中断安装可检测、可恢复或明确需人工处理（补齐 CHANGELOG 明示的未实现边界：断电恢复与并发安装串行化）。

**工作包**
1. 跨进程互斥：复用既有锁机制；超时检测与僵尸锁处理。
2. 安装检查点与恢复路径：中断检测 + 恢复/回滚命令（走既有 CLI 注册）。
3. 并发与断电验证：多进程并发安装对照；强制中断 + 恢复验证。

**验收**
- [ ] N 并发安装只有一个完整成功，其余明确拒绝或等待，无互相破坏
- [ ] 强制中断后：恢复成功或 RECOVERY_REQUIRED（不伪称成功）
- [ ] 与 F02/F12 修复不冲突（回归）

**边界**：不新建事务框架；复用既有 CAS/锁/前像机制。

## 十九、beta1.3.3 · 测试入口与端到端试点（E4）

> 独立计划：[beta1.3.3.md](2026-10-03-remediation/beta1.3.3.md)｜上一版：beta1.3.2｜下一版：beta1.3.4
> 依赖：[beta1.2.8](2026-10-03-remediation/beta1.2.8.md)、[beta1.3.0](2026-10-03-remediation/beta1.3.0.md)、[beta1.3.1](2026-10-03-remediation/beta1.3.1.md)、[beta1.3.2](2026-10-03-remediation/beta1.3.2.md)｜被依赖：[beta1.3.4](2026-10-03-remediation/beta1.3.4.md)、[beta1.3.5](2026-10-03-remediation/beta1.3.5.md)、[beta1.3.7](2026-10-03-remediation/beta1.3.7.md)

**版本目标**：回归与故障注入可发现、可运行；建立 3–5 个典型端到端场景（含真实派遣链）。

**工作包**
1. tests 入口分层：先覆盖已改模块；与既有 checks 职责区分（不搬 101 个检查文件）。
2. 端到端场景：简单任务治理、多官署协作、史馆召回、冲突检测（+ 可选安装全流程）。
3. 接入 CI：配置随提交进入仓库；E4 验收在本地既有 gate 执行（既有远端 CI 按 26.1 随本版发布流程执行，不作为 E4 的独立验收手段）；与既有 gate 并存，明确 scope。
4. 同入口的实际平台验收：Windows / macOS / Linux 上从公开入口执行安装 / 升级 / 恢复（不以"平台标签或桩"替代），作为 E2E 的平台子项。

**验收**
- [ ] tests 入口可发现、可重复运行；与 checks/发布/安装验收职责文档化区分
- [ ] 3–5 个 E2E 场景在隔离环境可回放
- [ ] CI 配置在仓库内可见、本地 gate 可执行且不降低既有门禁
- [ ] 三平台同入口的安装/升级/恢复实际验收记录（或明确标注未完成项）

**边界**：不改发布/安装/宿主验收脚本职责；不做"目录改名"式工作。

## 二十、beta1.3.4 · 文档批次（E5）

> 独立计划：[beta1.3.4.md](2026-10-03-remediation/beta1.3.4.md)｜上一版：beta1.3.3｜下一版：beta1.3.5
> 依赖：[beta1.2.4](2026-10-03-remediation/beta1.2.4.md)、[beta1.3.1](2026-10-03-remediation/beta1.3.1.md)、[beta1.3.3](2026-10-03-remediation/beta1.3.3.md)｜被依赖：无

**版本目标**：用户文档达到"可照做"程度；按具体内容改进，不新建平行材料。

**工作包**
1. quickstart：5 分钟首装 + 首个任务（与 F21 修复后的安装路径一致）。
2. Troubleshooting 扩充：按症状（安装失败 / CLI 慢 / 日志过大 / 派遣卡住）给命令级指引。
3. 典型场景示例：3–5 个（多仓库治理、官署配置、记忆检索等）。
4. 英文文档：**需另行授权**（不在本次授权内）。

**验收**
- [ ] 文档步骤照做可复现（附照做记录）
- [ ] 与当前命令面一致（无过期参数）
- [ ] 不新建与现有 wiki 重复的平行页面

**边界**：不重写 README 主体；英文文档待授权。

## 二十一、beta1.3.5 · 入口依赖与去 PyYAML 评估（E6）

> 独立计划：[beta1.3.5.md](2026-10-03-remediation/beta1.3.5.md)｜上一版：beta1.3.4｜下一版：beta1.3.6
> 依赖：[beta1.2.7](2026-10-03-remediation/beta1.2.7.md)、[beta1.2.8](2026-10-03-remediation/beta1.2.8.md)、[beta1.3.3](2026-10-03-remediation/beta1.3.3.md)｜被依赖：[beta1.3.6](2026-10-03-remediation/beta1.3.6.md)

**版本目标**：评估复杂 YAML 前置解析的替代方案（保持回退边界），给出"继续依赖 / 提供无依赖路径"的结论。预算口径：启动入口 / 快速预载预算 20 KiB = 20480 字节（`check_unified_cli` 的 normal startup entry 上限）；扩展精简 parser 不得使启动入口越限。

**工作包**
1. 需求盘点：实际用到的 frontmatter 语法边界。
2. 方案评估：扩展精简 parser 的可行性、风险、预算影响。
3. （如评估支持）小范围试点 + 回归；保持显式回退与提示。
4. 结论：数据 + 建议（是否进入实现）。

**验收**
- [ ] 评估文档：边界、方案、风险、预算测量
- [ ] 若试点：两后端一致性回归通过；20 KiB 预算不超
- [ ] 明确结论与后续决策材料

**边界**：不直接替换；不写完整 YAML 引擎。

## 二十二、beta1.3.6 · Rust / Node 网关与只读模块等价试点（E7）

> 独立计划：[beta1.3.6.md](2026-10-03-remediation/beta1.3.6.md)｜上一版：beta1.3.5｜下一版：beta1.3.7
> 依赖：[beta1.2.8](2026-10-03-remediation/beta1.2.8.md)、[beta1.3.1](2026-10-03-remediation/beta1.3.1.md)、[beta1.3.2](2026-10-03-remediation/beta1.3.2.md)、[beta1.3.5](2026-10-03-remediation/beta1.3.5.md)｜被依赖：[beta1.3.7](2026-10-03-remediation/beta1.3.7.md)、[beta1.3.8](2026-10-03-remediation/beta1.3.8.md)、[beta1.3.9](2026-10-03-remediation/beta1.3.9.md)

**版本目标**：以一个纯协议/只读模块做等价试点，量化"减少 Python 依赖"的真实收益。

**工作包**
1. 选点：纯协议/只读 API（如只读 MCP 工具或只读 CLI 命令）。
2. 等价实现 + 契约测试（相同 schema、错误语义、scope、ID、路径、记录）。
3. 量化：启动时间、无 Python 环境可用性、体积、维护成本。
4. 结论：是否值得扩大（写入/状态下沉另评）。

**验收**
- [ ] 等价测试通过（逐字段对照）
- [ ] 度量报告（含与现路径对比）
- [ ] 结论与后续建议

**边界**：不改状态写入/安装/恢复；Laya 训练保留独立 Python；推理先沿既有 HTTP seam，原生推理等价试点与回退按 2026-11-01 增补计划执行。

## 二十三、beta1.3.7 · 治理收益度量（E8）

> 独立计划：[beta1.3.7.md](2026-10-03-remediation/beta1.3.7.md)｜上一版：beta1.3.6｜下一版：beta1.3.8
> 依赖：[beta1.2.6](2026-10-03-remediation/beta1.2.6.md)、[beta1.2.9](2026-10-03-remediation/beta1.2.9.md)、[beta1.3.0](2026-10-03-remediation/beta1.3.0.md)、[beta1.3.3](2026-10-03-remediation/beta1.3.3.md)、[beta1.3.6](2026-10-03-remediation/beta1.3.6.md)｜被依赖：[beta1.3.8](2026-10-03-remediation/beta1.3.8.md)、[beta1.3.9](2026-10-03-remediation/beta1.3.9.md)

**版本目标**：用代表性真实任务度量治理收益，不靠自报分数。

**工作包**
1. 基准设计：业务成功/错误接受率、首次业务启动时间、工具轮次、预载/材料加载量、恢复耗时、用户打断。
2. 跑 3–5 个代表性任务（隔离环境）。
3. 报告：数据 + 结论 + 失败样本（含 90 分 58 秒案）。

**验收**
- [ ] 度量方法可复现（脚本/记录）
- [ ] 数据支撑结论；失败样本保留
- [ ] 不出现自评完成度百分比

**边界**：不建"评分系统"；不与产品 KPI 挂钩。

## 二十四、beta1.3.8 · Web UI 与插件机制评估（E9）

> 独立计划：[beta1.3.8.md](2026-10-03-remediation/beta1.3.8.md)｜上一版：beta1.3.7｜下一版：beta1.3.9
> 依赖：[beta1.3.1](2026-10-03-remediation/beta1.3.1.md)、[beta1.3.6](2026-10-03-remediation/beta1.3.6.md)、[beta1.3.7](2026-10-03-remediation/beta1.3.7.md)｜被依赖：[beta1.3.9](2026-10-03-remediation/beta1.3.9.md)

**版本目标**：评估治理控制台与插件扩展的可行性，给出进入实现的门槛。

**工作包**
1. Web UI 评估：只读优先、基于既有服务能力、本地运行；列出必要权限与风险。
2. 插件接口评估：扩展点、加载机制、与既有 governance 清单的关系。
3. 结论：原型计划或明确"不做"。

**验收**
- [ ] 评估文档：能力、权限、风险、工作量
- [ ] （可选）只读原型截图/演示
- [ ] 明确结论

**边界**：不建第二套状态/身份框架；不公网暴露；不自动安装。

## 二十五、beta1.3.9 · 标准化与 v1.0.0 准备（E10）

> 独立计划：[beta1.3.9.md](2026-10-03-remediation/beta1.3.9.md)｜上一版：beta1.3.8｜下一版：v1.0.0（外部锚点·无独立计划）
> 依赖：[beta1.2.9](2026-10-03-remediation/beta1.2.9.md)、[beta1.3.6](2026-10-03-remediation/beta1.3.6.md)、[beta1.3.7](2026-10-03-remediation/beta1.3.7.md)、[beta1.3.8](2026-10-03-remediation/beta1.3.8.md)｜被依赖：v1.0.0（里程碑）

**版本目标**：为 v1.0.0 准备决策材料：API 冻结评估、向后兼容策略、RC 方案。

**工作包**
1. 核心 API 清单与冻结评估（CLI 命令面、MCP 工具、court 状态机、清单格式）。
2. 向后兼容策略草案（废弃流程、兼容窗口）。
3. RC 阶段方案（时长、验收、回退）。
4. 决策材料汇总提交用户。

**验收**
- [ ] 三份材料齐备且内部一致
- [ ] 冻结范围与兼容策略有明确取舍说明

**边界**：不发布/不冻结 v1.0.0（冻结需用户批准）；本版自身发布按 26.1。

---

# 第三部分：跨版本机制

## 二十六、跨版本工程纪律

### 26.0 编排优先原则（用户 2026-10-05 拍板）

门禁（含 ACK、写集、容量等）不得被设计成"只允许单个写者 / 单个子智能体"的限制——这是**编排架构**，非必要限制应尽量抛弃：

- **保留（必要）**：直接上级层级、scope/write_set 冲突检测、容量事实、数据一致性类互斥（安装互斥/写锁等——属数据安全约束，非编排限制）、不默默扩权、不伪造身份；
- **放宽/抛弃（非必要）**：不得把"单实例只能承载一个业务""业务范围变化必须新 instance""同一 target 只能一个写者""容量拒绝后只能硬停""必须同一实例串行"当作硬门禁——改为**显式诊断 + 显式继续路径**（给出 `next_step`、计数可见、编排者在明确声明后可继续）；
- **ACK 限制（用户 2026-10-05 追加，优先废除）**：当前 ACK 类限制"完全起副作用"——**尽量放开**：凡"以 ACK/`preload_status` 为前提"的硬门禁（"未 ACK 不派业务"、reuse 候选强制 `preload_status=="PASSED"` 等）**默认废除**；**在允许的情况下直接删去 ACK 机制本身**（命令 / 字段 / 流程），不允许直接删除时**改良为诊断**（提示而非拒绝），不得新增对 ACK 的依赖。历史依据：最早 0.x 版本无 ACK 仍可用。ACK 机制以**轻量替代方案**替换（非简单删除）：用户明确其痛点是"太慢、治理过重、过于死板"，要求轻量替代且"工程化必要、不影响主要功能"——替代方案须满足：不阻塞主流程、无双层/多层校验、单一轻量信号或隐式完成 + 事后可追溯记录；由专项设计与实施（含既有检查与文档同步）。
- 若某处限制经论证必须保留，须在实施报告中给出**必要性论证**并单列受限项。
- **体积/规模预算（用户 2026-10-05 追加）**：体积类限制可**适度放宽**——入口预载预算（`ENTRY_PRELOAD_BUDGET_BYTES`，20 KiB）、便携源码预算（`references/manifests/source-state-budget.v1.json` 的 `portable_source.max_bytes/max_files`）、单文件行数预算（同 manifest 的 `source_lines`）；放宽须**最小必要**，并同步更新写死数值的检查与文档，在实施报告中单列「原值 → 新值｜理由｜影响面」。语义契约类限制（如白纸旨意/charter ≤2048 字符）与安全约束不在此列。

### 26.1 发布与 CI 验证（每版统一出口的组成部分）

- **触发条件**：本版验收通过后（出口清单全部达成；标 PARTIAL 的版本须经用户确认后才进入发布）；
- **发布动作**：推送到 GitHub、GitHub Release、npm 包发布（包版本号 = 本版号，dist-tag 按既有约定）；
- **CI 验证**：以既有 GitHub Actions 工作流执行验证；
- **CI 内容默认不改动**：不放宽门禁、不为过审修改检查集合；如某检查因平台/环境限制确实不可行，先提出方案、记录理由，经用户同意后才调整（优先"不改 CI"的其他解法）；
- **§26.0 豁免（避免与本节字面冲突）**：用户授权的机制替换（如 ACK 轻量替代）与预算放宽（§26.0）所引起的检查与文档变更，**不属于"为过审放宽"**；按 §26.0 记录（原值 → 新值｜理由｜影响面）并经用户确认后执行；
- **发布前核对与 publication_gates 判定**：`publication_gates` 为 **ref 级**门禁（仅列举的 ref 被 blocked，不是项目级禁发）。判定规则：本版发布所涉 ref 不在 blocked 列表 → 视为已解除、可发布；命中 blocked ref → 先报告，不强行发布（decretum-matrix 当前登记 `work/a02-baseline` 为 blocked，与本计划的 release 分支无直接关系；发布时以 `repo_control.py doctor` 的 `blocked_publication_refs` 输出为准）；
- **与根接受版本的关系**：发布（GitHub / npm）不自动推进 `workspace.yaml` 的 `version.current`；接受版本推进属根工作区治理动作，另行按用户指令执行（本计划不擅自改根工作区文件）；
- **证据**：Release 链接、npm 版本与 dist-tag、CI 运行回执与注释读取结果，记入本版执行记录与总纲执行记录。

### 26.2 其余纪律

1. 每版本统一出口：修复/实现 + 失败与成功对照（保留原始失败样本）+ 回归 + 文档同步 + 发布与 CI 验证 + 本文件执行记录。
2. 版本号连续占用：某版内容合并/推迟时后续顺延，不空号、不跳号。
3. Rust / Node 渐进迁移按 2026-11-01 增补推进：优先兼容上游与成熟网关复用，先只读/纯协议再依证据扩大；Laya 训练保留 Python，推理原生化须独立等价验证并有回退。
4. 治理收益用代表性真实任务度量；自报 95 分、checker PASS、未校准"完成度"不替代数据。
5. 不新造：第二套状态/身份/记忆框架、平行预载协议、完整 YAML 引擎、安装策略重写。

### 26.3 统一决策、宿主接续与追加式记忆（2026-11-01）

- 跨版本需求和采用方案见[增补计划](2026-11-01-memory-decision-gateway-roadmap.md)，一手事实见[来源说明](../research/2026-11-01-memory-decision-gateway-sources.md)。
- 采用统一逻辑入口、确定性策略、可替换语义决策器及现有宿主执行器；覆盖派遣/复用/换新、能力/模型路由、流程与记忆。Laya不是必需网关，规则足够时不调用模型，不可用或不可靠时交当前宿主模型。
- 记忆仅在上下文末尾追加；不重写system、tools或历史前缀。更正用新消息、压缩用新epoch，缓存效果需实际数据。
- 分层、时效、遗忘候选和重新激活沿现有史馆派生；不建立第二套记忆权威，不因年龄或模型建议自动删除权威记录。
- beta1.3.5/1.3.6 的旧“仅Node评估/模型服务保持Python”边界按本次增补细化；先复用成熟网关与协议，原生推理/写入迁移分别验收。研究未完成或试点不达标时保留旧后端，不视为新能力已实现。

### 26.4 史实职责与现代智能体适应化（2026-11-01）

- [职责与名称解耦增补](2026-11-01-office-duties-and-name-decoupling-plan.md)为本轮后续计划的职责来源。唐制为主要史实参照，现代职责、动态prompt、串并行和复用为明确的软件改编。
- 中书拟定与拆解、门下审议封驳、尚书统筹实施和六部专业职能保持分工；按需启用，不复刻全员常驻和古代流转次数。
- stable role/assignment/profile与display_name/skin分离；CEO、COO或人名不自动生成职责、权限或上级关系。身份包旧计划仍为PLAN_ONLY，不当作已实现。
- 统一语义骨架加按任务扩展，不生成第二份P00/身份账册，不为改名重写上下文前缀；审查、执行、汇总与记录分别留证。
- 分批进入1.2.2、1.2.8、1.2.9、1.3.1、1.3.3、1.3.4、1.3.6、1.3.8、1.3.9，原前置不变；不因历史来源推导普遍优于所有其他组织方式。

### 26.5 后续重构目标语言修订：C++ / Node 替代 Python / Rust（2026-12-13 · PLANNED_UNVERIFIED）

用户 2026-12-13 拍板：后续重构的目标语言改为 **C++ 或 Node**，不再采用 Python 或 Rust。本节只增补规划，不实施、不安装、不发布；具体技术差异、迁移顺序与回退方案归后续重构计划文档。

1. **弃用声明**：自本次修订起，Python 与 Rust 不再作为重构目标语言，后续重构规划中新增或重写的模块只用 C++ 或 Node。既有 Python 运行代码、已发布版本和 2026-10-03 / 2026-11-01 的历史条目不在本次修订范围内；是否迁移及迁移顺序由后续重构计划另行评估。

2. **Node 与 C++ 分层分工**（规划口径，按真实剖析调整）：

| 层 | 目标语言 | 职责 | 边界 |
| --- | --- | --- | --- |
| 宿主适配与接入 | Node | 宿主适配、CLI / MCP 接入、类型化决策、现有 Web 集成 | 承接 2026-11-01 §6 的 Node 分工；不按语言偏好新增网络跳数 |
| 数据路径与高频协议 | C++ | 网关数据路径、过滤 / 索引 / 排序、高频协议处理、原生推理候选 | 替代原 Rust 位置；逐模块契约对照、shadow、可回滚切换；写入 / 安装 / 恢复不随只读试点移交 |

3. **工程差异对照**（原 Python / Rust 路线 → 新 C++ / Node 路线，均为 PLANNED_UNVERIFIED）：

| 维度 | 原 Python / Rust 路线（2026-11-01 语境） | 新 C++ / Node 路线（2026-12-13 规划） | 待验证与风险 |
| --- | --- | --- | --- |
| 内存 / 并发安全 | Python（CPython）靠 GIL 串行化字节码执行；Rust 以所有权与借用检查在编译期约束 | Node 为单线程事件循环，CPU 密集走 Worker；C++ 不自动获得内存安全，靠 RAII、智能指针、代码审查与 sanitizer（ASan / UBSan / TSan）补足 | C++ 越界、悬垂指针与数据竞争须有工具链与回归证据；未验证 |
| N-API / ABI 绑定 | Rust 经 Node-API 原生绑定或独立进程接入 Node；Python 为现有运行时 | C++ 经 Node-API（原 N-API，可用 node-addon-api）绑定 Node；Node-API 设计上跨 Node 版本 ABI 稳定 | Node-API 之外的第三方原生依赖、C++ 运行库与构建工具链 ABI 不在其保证范围内；须逐版本实测；未验证 |
| 三平台构建与分发 | Rust 走 cargo 与预编译产物；Python 依赖解释器与可选 PyYAML | C++ 走 CMake 与预编译二进制（Windows / macOS / Linux）；Node 走 npm 依赖与打包 | 不要求使用者现场编译；架构、libc、签名、体积与便携源码预算须实测；未验证 |
| 网关 / 推理 / HTTP 生态复用 | 优先验证 TensorZero 的 Rust 网关，参照 vLLM Semantic Router，对照 LiteLLM；推理沿既有 HTTP seam | Node 侧 HTTP 与网关生态可直接复用；C++ 侧须重新评估现成 C++ 网关与推理运行库，不假定已有等价物 | 原“优先复用 Rust 网关”的选型口径不再作为目标；是否复用既有 Rust 组件及其边界归后续重构计划；未验证 |
| 测试与回滚风险 | Python 沿用既有回归与两后端一致性对照；Rust 试点要求契约等价、shadow 与可回滚切换 | Node 侧沿用契约测试；C++ 侧须补单元 / 契约测试、sanitizer、跨平台 CI 与崩溃转储 | C++ 故障通常是进程级崩溃，回退与恢复成本高于脚本语言；回退方案须先于扩大范围落地；未验证 |

4. **边界声明**：本节仅规划增补，不改动 beta1.2.7 代码与其发布说明，也不改写 2026-10-03 / 2026-11-01 的历史条目；§22、§26.2 第 3 条、§30 与各独立计划中的“Rust / Node”字样保留历史语境，目标语言以本节为准。§26.2 第 3 条与 beta1.3.6 边界中“Laya 训练保留 Python”的口径同样保留，其去留归后续重构计划。所有 C++ / Node 能力均为 PLANNED_UNVERIFIED，晋级按 §26.1 与证据回执另行验收。

## 二十七、文档任务（随版本滚动）

判定原则（最终版）：按具体内容改进，不再从零新建。

1. `README.md` / `docs/wiki/Installation.md`：首装显式投影步骤与验收说明（F21，1.2.4）。
2. `references/`：native bridge / 派遣 / 结诏契约随修复同步（F23 bootstrap 与 acceptance 契约**按 ACK 轻量替代口径**于 1.1.8 调整——格式/顺序规则降级或移除；F27 结诏格式卷于 1.2.9）。
3. `CHANGELOG.md`：逐版本条目，保留"未验证边界"声明格式。
4. 测试入口整理（1.3.3）；验收范围说明（CI / source / 安装 / 真实宿主四类集合显式区分）。
5. 本文件每版本追加"实施与证据"小节（或转 `.scratch` 工单归档），保留失败对照原文。
6. 增强线文档：1.3.0 rotation.json 契约、1.3.1 superCC 环境文档、1.3.5/1.3.6 评估报告、1.3.9 决策材料。

## 二十八、工单与建单流程

**工单草案**（按 issue-tracker 规范建 `.scratch/<feature-slug>/issues/NN-<slug>.md`）：

| 版本 | 工单 |
| --- | --- |
| 1.1.8 | `01-f24-fastopen-instance-id`、`02-f25-empty-write-set`、`03-f26-native-selector-strict`、`04-f23-canonical-followup`、`05-f22-preload-to-business`（依赖 01–04） |
| 1.1.9 | `06-f01-f02-f03-transaction-process-boundaries` |
| 1.2.0 | `07-f04-f05-f06-semantic-binding` |
| 1.2.1 | `08-f07-f08-supercc-truth-receipts` |
| 1.2.2 | `09-f09-f16-f18-public-surface-audit` |
| 1.2.3 | `10-f10-f12-install-entry-lock` |
| 1.2.4 | `11-f11-f21-recovery-semantics-first-install-docs` |
| 1.2.5 | `12-f13-resident-log-maintenance` |
| 1.2.6 | `13-f14-f15-recall-refresh-lan-download` |
| 1.2.7 | `14-f17-frontmatter-parser-parity` |
| 1.2.8 | `15-f19-f20-gate-fixture-isolation` |
| 1.2.9 | `16-f27-archive-receipt-contract` |
| 1.3.0–1.3.9 | `17`–`26`（增强线逐版一单，建独立计划时细化） |

**建单流程（先审再建）**：本总纲经审查 → 逐版生成独立计划（含导航块与互引）→ 建配套工单（引用版本计划）→ 总纲第二节回填独立计划链接 → 校验（无"待建"残留、每条引用可达）。

## 二十九、风险与未决问题

1. F23 与 F22 依赖真实宿主交互；无宿主证据时明确 PARTIAL。
2. F01/F02 复现为故障注入/临时 HOME 对照，非生产事故；修复保留正常路径正例。
3. 增强线部分方向（1.3.8/1.3.9）以评估为主，结论可能为"暂不实施"——属正常产出。
4. 报告内"完成度"类指标不作 KPI；验收以可回放证据与失败对照为准。
5. 本计划不授予：安装替换、外部 Issue/PR、跨仓库写入；发布按 26.1 于每版验收后执行。
6. C++ / Node 目标语言切换（§26.5，PLANNED_UNVERIFIED）：C++ 的内存与并发安全不随语言自动获得，Node-API 之外的原生依赖与工具链 ABI、三平台预编译分发矩阵都会扩大失败面；任一环节未实测即不得扩大迁移范围。写入、安装与恢复不随只读试点移交，回退方案与失败对照须先于扩大范围落地。

## 三十、路线总览

```
修复线（27 项发现）
  beta1.1.8  子智能体派遣链（F22–F26）            ★必含
  beta1.1.9  数据与进程边界（F01–F03）
  beta1.2.0  语义与计划绑定（F04–F06）
  beta1.2.1  superCC 事实回执（F07–F08）
  beta1.2.2  公共接口与审计（F09、F16、F18）
  beta1.2.3  安装入口与锁生命周期（F10、F12）
  beta1.2.4  安装恢复语义与首装说明（F11、F21）
  beta1.2.5  常驻日志维护（F13）
  beta1.2.6  召回刷新与 LAN 下载（F14、F15）
  beta1.2.7  前言解析一致性（F17）
  beta1.2.8  门禁与夹具隔离（F19、F20）
  beta1.2.9  归档回执契约（F27）

增强线（已授权）
  beta1.3.0  运行期日志封顶与可观测性
  beta1.3.1  superCC 依赖治理与验收
  beta1.3.2  安装互斥与断电恢复
  beta1.3.3  测试入口与端到端试点
  beta1.3.4  文档批次
  beta1.3.5  入口依赖与去 PyYAML 评估
  beta1.3.6  Rust / Node 网关与只读模块等价试点
  beta1.3.7  治理收益度量
  beta1.3.8  Web UI 与插件机制评估
  beta1.3.9  标准化与 v1.0.0 准备

  v1.0.0 生态扩展（预发布转正式，远期）
```

> 2026-12-13 路线修订（PLANNED_UNVERIFIED）：后续重构目标语言已改为 C++ / Node，不再采用 Python 或 Rust，详见 §26.5。

每版本统一出口：实现/修复 + 失败与成功对照 + 回归 + 文档同步 + 执行记录；版本号连续，不跳号；独立计划与工单按第三节交叉引用约定互相链接。

---

## 附录：审查与修订记录

### 2026-10-03 · 独立审查（第 1 轮）

- 审查方式：独立子代理只读审查（对照权威报告逐行比对 27 项发现与增强十项；抽查源码行号与关键事实）。
- 结论：需修改（阻断 2 项、建议 10 项）；覆盖与一致性、版本连续性、边界合规、依赖顺序、事实核验五项通过。
- 已修订：
  - 阻断 B1：beta1.1.7 与 v1.0.0 声明为"外部锚点·无独立计划"，导航块模板与链式规则同步改写；
  - 阻断 B2：导航块固定行增加"工单"行（六行制），工单映射以第二十八节为准；
  - 建议 S1：修正"116hotfix"笔误并补五模块限定、工作树状态描述、CHANGELOG"未实现边界"表述；
  - 建议 S2：补 1.3.7←1.2.6 依赖互引，依赖规则改为按各节声明；
  - 建议 S3：导航块"权威依据"标注仓库外只读与校验例外；
  - 建议 S4：明确 `.scratch` 归属、忽略属性与可达性校验例外，补工单三向映射；
  - 建议 S5：1.2.2 出口改为可断言项；1.3.1 验收补"附照做记录"；
  - 建议 S6：1.3.0 明确相对既有能力的增量与与 1.2.5 的分工，弃用"已根治"表述；
  - 建议 S7：1.3.5 补 20 KiB 预算口径（启动入口/快速预载，20480 字节）；
  - 建议 S8：1.3.3 CI 明确"配置入库、本地 gate 验收"（用户发布指令后，远端 CI 改由 26.1 承载）；
  - 建议 S9：第二节新增分级与排期说明（4 P1 / 22 P2 / 1 P3 与两处偏移理由）；
  - 建议 S10：1.3.3 新增"同入口实际平台验收"工作包与验收项。
- 结论：修订后达到"可执行"状态；下一动作＝生成 22 份版本独立计划 + 配套工单。
- 本记录不构成产品验收；权威结论仍以 consolidated-review.md 为准。

### 2026-10-03 · 用户指令：每版发布与 CI 验证

- 用户明确：每个版本在本版验收完成后，还要进行**发布**（GitHub + npm 包）并通过 **GitHub Actions CI 验证**；
- 除非 CI 验证太过困难，否则**不改 CI 验证的内容**（不放宽门禁、不为过审修改检查集合）；
- 已落实：总纲第一节边界第 1 条改写；新增 26.1"发布与 CI 验证"；22 份独立计划与工单同步更新。

### 2026-10-03 · 第 2 轮审查（发布条款回收）与收敛判定

- 审查方式：独立子代理全量复核（总纲 + 22 份计划 + spec + 26 工单；链接/路径/编号全量脚本核验）。
- 结论：不收敛 → 阻断 4 项（B1 publication_gates 判定缺失；B2 "不推送/须另行授权"旧口径与发布指令冲突 5 处；B3 第 29 节"不授予发布"残留；B4 beta1.1.8 证据路径不存在）、建议 6 项（S1–S6）。
- 已修订：B1（26.1 补 ref 级判定与 `version.current` 关系）；B2（清理 beta1.2.8 / beta1.3.3×2 / 工单 15 / 工单 20 / 总纲 1.3.3 章节）；B3（第 29 节改写）；B4（证据路径改根工作区绝对路径）；S1（清除"未定"残留）；S2（1.3.1 历史收据表述，工单 18 同步）；S3（22 份工单行措辞统一）；S4（依赖枚举注明"不穷举"）；S5（补 F18 第三处偏移——第 1 轮记录中的"两处偏移"为当时状态，正文已更新为三处）；S6（模板示例路径注）。
- 复核结论：**收敛**——B1–B4/S1–S6 全部修复验证通过，无新阻断、无新矛盾、无字符损坏；遗留 6 项均为文风/记录级。
- 收敛条件（防过拟合）：仅"实质问题"（事实错误、覆盖缺失、边界/要求冲突、不可执行）驱动修订；文风/措辞级问题不阻断收敛，不再为措辞反复迭代。

### 2026-10-05 · 三项方向拍板与一致性 loop

- 用户拍板三项**跨版本方向**并写入 §26.0：①**编排优先**（门禁不得限制成单写者/单子智能体，非必要限制抛弃；保留层级/写集冲突/容量事实/数据一致性互斥/不扩权）；②**体积预算最小必要放宽**（入口预载 20 KiB / `portable_source` / `source_lines`，须记录并同步检查）；③**ACK 轻量替代**（当前 ACK 限制优先废除；隐式完成 + 可选补录；不得新增 ACK 依赖）。
- **一致性 loop（5 轮）**：第 1–2 轮自查修订 6 处；第 3 轮独立复核发现 6 条（C1–C6）；第 4 轮定向验证 9/9；第 5 轮独立复审判 C1/C2/C3/C5/C6 完整修复、遗留 L1（§4.5 未标 ACK 例外）与 L2（第一节边界与 §26.1 豁免口径不一致）→ 本轮已修复。
- **同步落盘**：ACK 轻量替代设计（`evidence/ack-lightweight-replacement-design-20261005.md`）、F22 实施设计（含作废注记）、F23/F22 真实验收清单。

### 2026-10-09 · beta1.1.9 接续源码收口（普通协作）

- 沿用 TASK-001、TASK-022 和原 8 文件修改，在受管 successor `release/beta1.1.9 @ 053e5e2` 接续；原 beta118 工作副本与共享看板保持。只增加已证实缺失的真实进程创建标记生产字段，复用 `ensure_shiguan_autosync.py`，没有新建身份、锁或事务框架。
- F03 命令列表解析、同 PID/同命令但创建标记不同、权限/查询失败保留记录均有 RED/GREEN；F01 create B 前恢复 A、外部合法漂移冲突保留与 marker phase 落后保留通过；F02 只读 planner 零写、安全锁祖先、短超时/异常释放和既有隔离并发安装通过。详见 [beta1.1.9 执行记录](2026-10-03-remediation/beta1.1.9.md#8-执行记录实施时填写) 及 successor `.scratch/beta119-closeout/`。
- 已完成本地整文件回归：completion 24 cases；安装 75 cases、配置 31 cases，errors=[]；autosync safety 32 workers/seen_ids=32，private pending 正文读取 0、真实 daemon stop 0。Windows 真实创建时间字段只读样本 exit 0。
- 账本写入而下一 phase marker 持久化失败仍需人工恢复。Linux 创建标记绑定 boot_id 与内核 clock ticks；其他无可靠创建标记的 POSIX 仅 watchdog fail-closed。stage3 既有漂移仍归 TASK-023；CI 内容不改。
- active metadata 推进到 beta1.1.9 源码候选。工程 lane 不提交、不安装、不外部发布；GitHub 与本机 private candidate 是本轮目标，npm beta1.1.8 快照保持，本轮未执行 npm publish。最终提交、source gate、候选/安装与远端回读各需独立证据。


### 2026-11-01 · 需求收敛与后续计划增补（未实施）

- 纳入腾讯分层/时效记忆、DeepSeek Superagent/Harness 的编排边界，以及覆盖广泛语义判断的可替换决策层。
- 采用统一入口与规则/语义/执行分离；成熟Rust网关优先复用评估，Laya不可用或不可靠回退宿主模型。
- 用户要求记忆只在末尾追加，保持既有上下文前缀；Rust/Node迁移按兼容、质量和净成本分批推进。
- 更新14份后续独立计划及正反依赖，保留原F/E条目与历史实施记录；本次未实施代码、未更改版本、未安装或发布。

### 2026-11-01 · 职责史实与智能体适应化增补（未实施）

- 按用户最新澄清，三省六部具体职责以史实为基线，现代智能体职责与工作方式另列；名称例子不作固定职务映射。
- 新增职责、动态结构化任务、名称skin和历史/现代对照计划，续接既有身份包PLAN_ONLY设计；同步9个后续版本。
- 原记忆/网关/宿主回退/末尾追加与Rust/Node计划保持；无现用profile、dossier、代码、版本或发布修改。

### 2026-12-13 · 后续重构语言路线增补（未实施）

- 用户拍板：后续重构的目标语言改为 C++ 或 Node，不再采用 Python 或 Rust；本轮只增补计划，未实施代码、未更改版本、未安装或发布。
- 新增 §26.5（弃用声明、Node / C++ 分层分工、工程差异对照、边界声明），§29 增一条切换风险；第二节版本表更新 beta1.2.7 状态，并对 beta1.3.5 / beta1.3.6 的目标语言加注。
- 联动同步：[2026-11-01 演进计划](2026-11-01-memory-decision-gateway-roadmap.md) §6 与 beta1.3.5、beta1.3.6 独立计划各增一段 2026-12-13 路线修订（PLANNED_UNVERIFIED）；2026-11-01 原文与 Rust / Node 历史语境不改写。
- beta1.2.7 仍聚焦 F17 前言解析一致性，不受本增补影响；具体技术差异、迁移顺序与回退方案归后续重构计划文档。
