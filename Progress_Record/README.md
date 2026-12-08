# EulerCompat 过程记录与阶段计划总纲

> 本目录用于沉淀 13 天开发周期的阶段计划、验收记录与过程性资料。
> 竞赛规则明确要求提交「各阶段的过程性文档、开发历史、线上仓库提交记录」，因此本目录的每一份记录都是**交付物的一部分**，不是可选项。

## 1. 项目与赛题基线

| 项目 | 内容 |
|---|---|
| 项目名 | EulerCompat — 面向 openEuler 的软件兼容性分析与迁移辅助平台 |
| 赛道 | 操作系统应用开发（基于开源操作系统的应用程序 / 系统工具方向） |
| 团队规模 | 2 人（A、B） |
| 开发周期 | 13 天（**D1–D13 = 2026-12-11 — 2026-12-23**，12-23 为最终提交截止日） |
| 提交平台 | 竞赛 GitLab（按技术方案要求：项目名 `OS应用开发-EulerCompat`，描述含高校、队伍 ID、队伍名） |
| 代码许可 | Apache-2.0 |
| 文档许可 | CC-BY-SA 4.0 |
| 需求基线 | **《软件需求分析报告》**（`../软件需求分析报告.md`，V1.0） |

### 1.1 三份输入文档的分工

| 文档 | 定位 | 用途 |
|---|---|---|
| `../README.md` | 赛题描述 | 了解题目要求与原则 |
| `../HANDOFF.md` | 交接与执行建议 | 了解风险、分工与演示思路 |
| `../软件需求分析报告.md` | **需求基线（团队产出）** | 每条需求有编号（FR/NFR/UC），是计划、实现、测试、验收的唯一需求依据 |

**需求编号约定：** 功能需求 `FR-<组>.<序号>`、非功能需求 `NFR-<类>.<序号>`、用例 `UC-<序号>`。各阶段计划的「需求映射」行说明该阶段实现哪些需求；实现与测试必须能追溯到编号（见第 7 节追踪机制）。

### 评分权重与投入映射

| 评分项 | 权重 | 本计划中的对应动作 |
|---|---|---|
| 代码 | 30% | S2–S4 的后端/分析/前端实现 |
| 文档 | 30% | **每个 sprint 增量撰写设计文档**，S5 只做合稿与打磨 |
| 有助于操作系统教学 | 10% | 教学案例文档 + 可控演示数据集（S4/S5） |
| 软件工程规范 | 10% | 分支规范、Conventional Commits、pytest、CI、docstring、lint |
| 现场演示 + 答辩 | 20% | S5 演示脚本、录屏兜底、两次彩排 |

**关键判断：** 文档占 30%，若把设计文档压到最后两天写，必然降级为流水账。因此本计划把设计文档拆成章节，随 sprint 产出。

## 2. 阶段划分总览

### 2.1 日历映射（D1 = 2026-12-11，D13 = 2026-12-23 截止）

| 计划日 | 日期 | 星期 | 阶段 | 计划日 | 日期 | 星期 | 阶段 |
|---|---|---|---|---|---|---|---|
| D1 | 12-11 | 五 | Sprint 01 | D8 | 12-18 | 五 | Sprint 03 |
| D2 | 12-12 | 六 | Sprint 01 | D9 | 12-19 | 六 | Sprint 04 |
| D3 | 12-13 | 日 | Sprint 02 | D10 | 12-20 | 日 | Sprint 04 |
| D4 | 12-14 | 一 | Sprint 02 | D11 | 12-21 | 一 | Sprint 04 |
| D5 | 12-15 | 二 | Sprint 02 | D12 | 12-22 | 二 | Sprint 05 |
| D6 | 12-16 | 三 | Sprint 03 | **D13** | **12-23** | **三** | **Sprint 05 / 截止** |
| D7 | 12-17 | 四 | Sprint 03 | | | | |

> **日历使用说明：** 本表按"13 天、截止 12-23"排期，含 4 个周末工作日（D2、D3、D9、D10）。若团队自 12-08 起提前启动，可将 12-08 — 12-10 作为 **D0 预热日**，优先消化 Sprint 01 中的仓库建立、环境搭建、数据侦察（见各 PLAN 第 3 节），其余日期整体提前 3 天，12-21 — 12-23 顺延为缓冲与提交期。

### 2.2 阶段总览

| 阶段 | 天数 | 日期 | 主题 | 里程碑 | 门禁 | 预算 |
|---|---|---|---|---|---|---|
| Sprint 01 | 2 | 12-11 — 12-12 | 立项、数据验证、契约冻结、脚手架 | M1 可导入 | G1 | 32 人时 |
| Sprint 02 | 3 | 12-13 — 12-15 | 数据管道 + 核心 API + 应用骨架 | M2 可查询 | G2 | 48 人时 |
| Sprint 03 | 3 | 12-16 — 12-18 | 依赖图算法 + 依赖浏览与图可视化 | M3 可分析 | G3 | 48 人时 |
| Sprint 04 | 3 | 12-19 — 12-21 | 影响分析 + 可解释风险 + 报告导出 | M4 可解释闭环 | G4 | 48 人时 |
| Sprint 05 | 2 | 12-22 — 12-23 | 加固、演示、文档合稿、交付 | M5 可交付 | G5 | 32 人时 |

**总预算 208 人时**（2 人 × 13 天 × 8h），与各 PLAN 的 WBS 工时合计一致。

### 里程碑定义

- **M1 可导入：** 能用脚本读取一份兼容性报告和一份包元数据，并输出结构化统计。
- **M2 可查询：** 数据入库，任务/包检索/包详情可通过 API 与页面使用。
- **M3 可分析：** 正向依赖、反向依赖、闭包、路径、环检测可用，边界用例有标准答案。
- **M4 可解释闭环：** 从问题/依赖出发做影响分析，生成带规则与证据的风险结论，导出报告。
- **M5 可交付：** 干净环境可复现启动，文档/视频/过程记录齐全，演示可稳定执行。

## 3. 目录索引

```
EulerCompat/
├── 软件需求分析报告.md                          # 需求基线（FR/NFR/UC/追踪矩阵）
├── README.md                                    # 赛题描述
├── HANDOFF.md                                   # 交接说明
└── Progress_Record/
    ├── README.md                                # 本文件：总纲、全局契约、协作规则
    ├── _TEMPLATE_PLAN.md                        # 阶段计划模板（后续复用）
    ├── Sprint01_D1-D2_Data-Validation-and-Scaffold/PLAN.md
    ├── Sprint02_D3-D5_Data-Pipeline-and-App-Shell/PLAN.md
    ├── Sprint03_D6-D8_Dependency-Analysis/PLAN.md
    ├── Sprint04_D9-D11_Impact-Risk-and-Report/PLAN.md
    └── Sprint05_D12-D13_Hardening-Demo-and-Delivery/PLAN.md
```

每份 `PLAN.md` 的固定结构（11 节；Sprint 05 另含「交付清单」「答辩问答准备」两节）：**阶段信息 → 目标与量化指标 → 范围（Must/Should/Won't）→ 前置条件 → WBS 工作分解（任务编号/工时/依赖/产出/验证）→ 逐日日程 → 交付物 → 技术要点 → 测试计划 → 验收标准（含可执行命令）→ 阶段结束记录**。

**工时口径：** WBS 中「预估」为**人时**；共同任务（S*-X-*）为**每人**投入，故每阶段合计 = A 类 + B 类 + 2×共同 = 该阶段预算（32/48/48/48/32 人时）。

每份 `PLAN.md` 末尾的「阶段结束记录」区块，**阶段结束时必须当场填写**，否则视为该阶段未完成。

## 4. 全局技术契约（跨阶段唯一事实来源）

以下契约在 Sprint 01 冻结为 `docs/api/contract-v0.1.md`，此后任何变更必须新增 ADR 并同步修改前后端。

### 4.1 仓库结构（单仓，对应竞赛要求的一个 GitLab 项目）

```
EulerCompat/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── core/config.py
│   │   ├── db/                 # session, base, init_db
│   │   ├── models/             # task, batch, package, dependency, issue, assessment
│   │   ├── schemas/            # pydantic 请求/响应
│   │   ├── api/routes/         # tasks, imports, packages, dependencies, impact, issues, assessments, reports
│   │   ├── services/           # import, dependency, impact, risk, report
│   │   ├── adapters/           # report_json, rpm_metadata
│   │   └── repositories/
│   ├── tests/
│   │   ├── unit/
│   │   ├── api/
│   │   └── fixtures/           # 手工构造的依赖图标准答案
│   ├── scripts/                # init_db.py, seed_demo.py, perf_check.py, spike_*.py
│   └── requirements.txt
├── frontend/
│   └── src/ (pages, components, services, types)
├── data/
│   ├── samples/raw/            # 原始下载物（报告、repodata）
│   ├── samples/real/           # 真实数据（含来源说明）
│   ├── samples/synthetic/      # 合成数据（文件名必须含 SYNTHETIC）
│   └── demo/                   # 演示数据集
├── docs/
│   ├── design/                 # 设计文档（主交付物）
│   ├── api/                    # 契约与 OpenAPI
│   ├── adr/                    # 架构决策记录
│   ├── teaching/               # 教学案例
│   └── reports/                # 测试报告、性能实测
├── Progress_Record/            # 本目录
├── README.md
├── LICENSE                     # Apache-2.0
└── .gitlab-ci.yml
```

### 4.2 软件包身份（package identity）

**不得只用包名作为全局唯一键。** 同一任务内软件包身份为：

```
package_uid = sha1(f"{task_id}|{name}|{epoch}|{version}|{release}|{arch}|{repository}")[:16]
```

- 唯一约束：`(task_id, name, epoch, version, release, arch, repository)`。
- 不同任务的数据必须隔离，禁止跨任务合并。
- API 路径中的 `{pkg_id}` 使用 `package_uid`；按名称查找通过检索接口或 `?name=` 参数完成。

> 与 README 第 6 节 `/packages/{name}` 的差异：名称不是唯一身份，直接以 name 作路径键会产生歧义（同名不同版本/架构）。此为 ADR-002，需在契约文档中说明。

### 4.3 依赖边方向

**统一约定：`A → B` 表示软件包 A 依赖软件包 B。** 数据库、API、图可视化、文档、答辩口径必须一致。

### 4.4 枚举与映射

| 维度 | 统一枚举 | 说明 |
|---|---|---|
| 依赖类型 | `requires` / `recommends` / `suggests` / `supplements` / `enhances` / `provides` / `obsoletes` / `conflicts` / `unknown` | 首期仅 `requires` 参与完整分析；其余存储并标记 `coverage=false` |
| 版本关系 | `EQ` / `GE` / `GT` / `LE` / `LT` | 无法解析记为 `unknown` + 原文 |
| 严重程度 | `critical` / `high` / `medium` / `low` / `info` | 保留 `raw_severity` 原文，映射规则写入文档 |
| 问题类别 | `dependency_missing` / `version_mismatch` / `abi_compat` / `config_env` / `service_runtime` / `security` / `other` | 保留 `raw_category` |
| 问题状态 | `open` / `in_progress` / `verified` / `ignored` | 状态变更写 `issue_status_history` |
| 风险等级 | `low` / `medium` / `high` / `unknown` | `unknown` 不是错误，是"证据不足"的正式结论 |

### 4.5 API 契约（v0.1，Sprint 01 冻结）

| 方法 | 路径 | 功能 |
|---|---|---|
| POST | `/api/tasks` | 创建分析任务 |
| GET | `/api/tasks` | 任务列表 |
| GET | `/api/tasks/{task_id}` | 任务详情 |
| POST | `/api/tasks/{task_id}/imports/reports` | 上传兼容性报告（multipart） |
| POST | `/api/tasks/{task_id}/imports/packages` | 上传包元数据（multipart） |
| GET | `/api/tasks/{task_id}/imports` | 导入批次列表 |
| GET | `/api/tasks/{task_id}/packages` | 检索（q/arch/repo/batch/page/size/sort） |
| GET | `/api/tasks/{task_id}/packages/{pkg_id}` | 包详情 |
| GET | `/api/tasks/{task_id}/packages/{pkg_id}/dependencies` | 正向依赖 |
| GET | `/api/tasks/{task_id}/packages/{pkg_id}/dependents` | 反向依赖 |
| GET | `/api/tasks/{task_id}/packages/{pkg_id}/closure` | 依赖闭包（`include_self`、`depth`、`limit`） |
| GET | `/api/tasks/{task_id}/packages/{pkg_id}/paths?target=` | 依赖路径 |
| GET | `/api/tasks/{task_id}/impact` | 影响范围（`package_id` 或 `issue_id`，`direction`） |
| GET | `/api/tasks/{task_id}/issues` | 问题列表（severity/category/status/package） |
| PATCH | `/api/issues/{issue_id}` | 更新状态/备注 |
| POST | `/api/tasks/{task_id}/assessments` | 生成风险评估 |
| GET | `/api/tasks/{task_id}/assessments/{aid}` | 评估详情 |
| GET | `/api/tasks/{task_id}/reports/{rid}/export?format=json\|md` | 导出报告 |
| GET | `/api/tasks/{task_id}/overview` | 仪表盘统计 |

统一错误格式：

```json
{ "error": { "code": "PACKAGE_NOT_FOUND", "message": "human readable", "details": {} } }
```

状态码：400 参数错误、404 资源不存在、409 重复冲突、422 校验失败、500 内部错误。

### 4.6 风险规则（Sprint 04 实现）

| 规则 | 触发条件 | 影响 |
|---|---|---|
| R1 | 必需依赖缺失（`resolved=false` 且 `requires`） | high |
| R2 | 版本约束不满足 | high |
| R3 | 依赖链上存在 critical/high 兼容问题 | 按问题等级提升 |
| R4 | 反向影响范围超过阈值（默认 10） | 提升处理优先级，**不改变兼容性结论** |
| R5 | 元数据不完整 / 未解析依赖 / 覆盖不全 | 置信度降级，结论可为 unknown |
| R6 | 依赖环 | medium 提示 |

**硬性要求：** 任何非 `unknown` 的风险结论必须包含 `rule_id`、证据字段、受影响包与依赖路径；数据不足时必须返回 `unknown` + `unknowns[]`，不得默认 low。

### 4.7 完成定义（Definition of Done）

一个功能只有同时满足以下条件才算完成：

1. 代码实现并有 docstring/必要注释；
2. 有对应测试（服务层逻辑必须有单元测试）；
3. 契约未破坏，或已通过 ADR 更新契约并同步前后端；
4. 提交信息符合规范，已推送到 GitLab；
5. 涉及用户可见行为时，设计文档对应章节已补充。

## 5. 协作机制

### 5.1 分工原则

- **成员 A：数据与分析后端。** 适配器、数据模型、导入管道、依赖图算法、影响分析、风险规则、报告生成、后端测试。
- **成员 B：应用与交互。** 前端页面与交互、API 联调、依赖图可视化、风险与报告界面、导出流程、演示脚本。
- **共同：** 数据契约、API 契约、演示案例、验收核对、文档审阅。

**单写者原则：** 契约文件、数据库模型、设计文档同一章节同一时间只有一人修改，避免合并冲突。

### 5.2 分支与提交

- `main` 保护分支，始终可运行；功能在 `feat/<sprint>-<topic>` 分支开发。
- 通过 GitLab Merge Request 合并（即使两人也走 MR，留痕利于过程性评分）。
- Conventional Commits：`feat:` `fix:` `docs:` `test:` `refactor:` `chore:`。
- 每人每天至少 3 次有意义的提交；阶段末打 tag：`s1`…`s5`，最终 `v1.0.0`。

### 5.3 每日节奏

| 时间 | 活动 | 产出 |
|---|---|---|
| 09:30 | 15 分钟站会（昨天/今天/阻塞） | 阻塞项进入风险登记册 |
| 18:00 | 集成合并 + 10 分钟演示增量 | `main` 保持可运行 |
| 阶段末 | 30 分钟评审 + 填写阶段记录 | `PLAN.md` 完成记录 + tag |

### 5.4 风险登记册（滚动更新）

| 编号 | 风险 | 概率/影响 | 触发条件 | 应对 |
|---|---|---|---|---|
| R-01 | 拿不到真实兼容性报告 | 高/高 | D2 结束仍无样例 | 立即启用明确标注的合成数据，不阻塞开发；继续寻找并在文档说明 |
| R-02 | 环境不可用（Node 缺失、Python 3.14 兼容性） | 中/中 | D1 环境搭建超 4h | Node 用便携版装到 `tools/node`；Python 依赖失败则用 Docker `python:3.12` 跑测试 |
| R-03 | RPM 依赖语义超范围 | 高/中 | S2–S3 | 只保证 `requires` 主链路，其余显式 `coverage=false`，UI 与文档标注"未覆盖" |
| R-04 | 两人协作冲突 | 中/中 | 出现同文件冲突 | 单写者 + 契约冻结 + 小步提交 |
| R-05 | 前端拖期 | 中/高 | S3 结束图交互未完成 | 降级为静态图/表格，不阻塞闭环 |
| R-06 | 文档与演示时间不足 | 高/高 | S4 结束文档 < 50% | 文档增量已拆入各 sprint；S5 只合稿 |
| R-07 | 赛道边界被质疑 | 中/高 | 评审/导师反馈 | D1 与导师确认并留记录；强调"应用平台"而非"包管理器" |
| R-08 | 演示环境故障 | 中/高 | 彩排失败 | 录屏兜底 + Docker 镜像 + 离线演示数据 |

### 5.5 范围熔断顺序（进度落后时按序裁剪）

1. 复杂图交互（展开邻居/动画）→ 静态图或表格；
2. 多格式导入（只保留 JSON）→ 放弃 XML/YAML 适配；
3. React 前端 → 静态页 + ECharts（FastAPI 直接托管）；
4. 仪表盘图表 → 数字卡片；
5. Markdown 报告 → 仅 JSON 报告。

**绝不允许裁剪：** 报告导入、包检索、依赖闭包、影响分析、风险证据链、报告导出。这六项构成 MVP 闭环，缺一即不满足赛题验收。

## 6. 资源与预算假设

- 每人每天有效投入按 8 小时估算，总计约 **208 人时**。
- 粗分配：后端与分析约 90h，前端与联调约 70h，文档约 30h，演示与答辩约 18h。
- 无额外缓冲日，因此**门禁未通过时必须当场触发范围熔断**，而不是顺延。
- 不引入需要 GPU、云服务或大模型 API 的依赖；全部能力本地可运行。

## 7. 需求追踪机制

本项目用「需求编号 ↔ 阶段 ↔ 测试 ↔ 文档章节」四向追踪保证可验收性：

1. **计划层：** 每份 `PLAN.md` 的头部有「需求映射」行，声明本阶段实现哪些 FR/NFR。
2. **实现层：** 代码模块与需求编号对应（如风险规则 R1–R6 对应 FR-7.1，测试名 `test_risk_r1_missing_dep`）。
3. **测试层：** 每份 PLAN 的「测试计划」列出命名用例，用例名可反查需求。
4. **文档层：** 设计文档章节与需求组对应（追踪矩阵见 SRS 第 11 章）。
5. **验收层：** 阶段门禁的验收项直接引用需求编号，未实现的需求必须在「阶段结束记录」中说明原因。

**变更规则：** 任何需求变更先写 ADR，再更新 SRS 版本号（V1.0 → V1.1），最后同步计划与追踪矩阵；未走变更流程的实现视为范围外，须在文档中标注。

## 8. 使用说明

1. 每个阶段开始时，先读本文件第 4 节契约，再读对应 `PLAN.md`。
2. 每日站会后在当天任务的复选框上打勾（可直接编辑 `PLAN.md`）。
3. 阶段结束时填写「阶段结束记录」，并更新本文件的风险登记册。
4. 若契约发生变更，先在 `docs/adr/` 新增 ADR，再改代码，最后回写本文件。
