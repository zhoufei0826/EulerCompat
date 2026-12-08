# Sprint 02 — 数据管道与核心 API / 应用骨架

| 项目 | 内容 |
|---|---|
| 阶段编号 | Sprint 02 |
| 时间 | **D3–D5 = 2026-12-13（日）— 12-15（二）**，共 3 天 / 48 人时 |
| 主题 | 把"能解析"变成"能入库、能查询、能展示" |
| 里程碑 | M2 可查询 |
| 门禁 | G2 |
| 主责 | A 后端与数据；B 前端与联调 |
| 前置条件 | G1 通过；契约 v0.1 冻结；报告与包元数据样例可用 |
| 需求映射 | FR-1.1–1.5、FR-2.1–2.10、FR-3.1–3.7、FR-5.1/5.2、FR-9.1（骨架）、NFR-P1/P3、NFR-R1–R3 |

## 1. 阶段定位与目标

本阶段建立系统的**数据底座**与**应用骨架**。完成后，用户能创建任务、导入数据、检索软件包并查看详情——这是后续所有分析能力的输入前提。

### 1.1 成功定义

> D5 结束时，从空数据库开始，通过页面完成「创建任务 → 上传报告 → 上传包元数据 → 搜索软件包 → 打开详情」全流程，重复导入不产生重复记录。

### 1.2 量化目标

| 指标 | 目标值 | 测量方式 |
|---|---|---|
| 报告导入成功率 | ≥ 95%（固定样例） | 导入统计与源文件比对 |
| 包元数据导入 | ≥ 500 包 < 60s | 计时 |
| 导入幂等 | 二次导入 `created=0` | 自动化断言 |
| 检索 p95 | < 300ms（5 000 包） | `perf_check.py` |
| 后端测试 | ≥ 20 个全绿 | `pytest -q` |
| 可用页面 | 任务/导入/列表/详情 4 页 | 浏览器走查，无 console error |
| CI | 流水线通过 | GitLab pipeline |

## 2. 阶段范围

### 2.1 Must（9 项）

- [ ] M-1 数据库模型与初始化脚本（task / import_batch / package / dependency / issue）。
- [ ] M-2 导入服务：报告与包元数据入库，事务化，失败可回滚。
- [ ] M-3 数据校验：必填、版本格式、重复、依赖表达式可解析性。
- [ ] M-4 任务 API：创建、列表、详情。
- [ ] M-5 检索 API：关键字、架构、仓库、批次、分页、排序。
- [ ] M-6 包详情 API：元数据 + 依赖计数 + 关联问题计数 + 来源批次。
- [ ] M-7 导入批次 API：列表与统计。
- [ ] M-8 前端：任务页、导入页、包列表页、包详情骨架。
- [ ] M-9 测试：导入与检索 API 测试；CI 跑 pytest。

### 2.2 Should（4 项）

- [ ] S-1 导入幂等策略（同内容批次重复导入不新增行）。
- [ ] S-2 导入错误报告：逐行错误 + 原因分类，可查看。
- [ ] S-3 仪表盘概览 API（简版：包数、问题数、批次数）。
- [ ] S-4 `docs/api/openapi.json` 自动导出。

### 2.3 Won't

- 不做依赖图算法与图可视化（S3）。
- 不做风险评估与报告导出（S4）。
- 不做多格式适配（仅 JSON 报告 + repodata/包清单）。

## 3. 前置条件与依赖

| 依赖项 | 由谁提供 | 说明 |
|---|---|---|
| 契约 v0.1 | S1 | 字段名、枚举、错误格式不得随意变更 |
| 解析 spike 结论 | A（S1） | 字段映射与失败分类 |
| 前端骨架 | B（S1） | 5 路由与布局 |
| 测试样例数据 | A（S1） | `data/samples/` 固定小样本 |

## 4. WBS 工作分解与工时

> 本阶段预算 48 人时（A 24h + B 24h）。

> **工时口径：**「预估」为**人时**；共同任务（S*-X-*）为**每人**投入，计入每人合计各一份，故总计 = A 类 + B 类 + 2×共同。

### 成员 A（后端与数据，24h）

| 任务编号 | 任务 | 预估 | 依赖 | 产出物 | 验证方式 |
|---|---|---|---|---|---|
| S2-A-01 | 数据库模型设计（5 实体 + 关系） | 2h | 契约 | `app/models/*` | ER 与契约字段一致 |
| S2-A-02 | `init_db.py` + 唯一约束/索引 | 1.5h | A-01 | 初始化脚本 | 重复插入报 409 |
| S2-A-03 | `adapters/report_json.py` 正式版 | 2.5h | S1 映射表 | 适配器 | 样例解析统计正确 |
| S2-A-04 | `adapters/rpm_metadata.py` 正式版 | 2h | S1 映射表 | 适配器 | 同上 |
| S2-A-05 | 校验器（必填/版本/重复/依赖表达式） | 1.5h | A-01 | `services/validator.py` | 坏数据用例断言 |
| S2-A-06 | `import_service.py` 事务导入 | 2h | A-03/04/05 | 服务 | 失败可回滚 |
| S2-A-07 | 任务 API（创建/列表/详情） | 1.5h | A-01 | 路由 | 测试通过 |
| S2-A-08 | 检索 API + 分页排序 | 2.5h | A-01 | 路由 | 测试通过 |
| S2-A-09 | 包详情 API | 1.5h | A-01 | 路由 | 测试通过 |
| S2-A-10 | 导入批次 API + 错误报告 | 1h | A-06 | 路由 | 测试通过 |
| S2-A-11 | 幂等与内容哈希 | 1.5h | A-06 | 服务 | 二次导入断言 |
| S2-A-12 | 后端测试（≥ 12 个） | 2h | A-07…A-11 | `tests/api/*` | `pytest -q` |
| S2-A-13 | OpenAPI 导出 + `.gitlab-ci.yml` | 1h | A-07…A-10 | 配置 | CI 绿 |
| S2-A-14 | 性能基线（5 000 包） | 0.5h | A-08 | `docs/reports/S2-perf.md` | 记录 p95 |

### 成员 B（前端与联调，24h）

| 任务编号 | 任务 | 预估 | 依赖 | 产出物 | 验证方式 |
|---|---|---|---|---|---|
| S2-B-01 | API client + TS 类型（按契约手写） | 2.5h | 契约 | `src/services/`、`src/types/` | 与 OpenAPI 比对 |
| S2-B-02 | 全局布局/导航/任务上下文 | 1.5h | — | 布局组件 | 5 路由一致 |
| S2-B-03 | 任务页（列表 + 创建表单） | 3h | B-01 | 页面 | 可创建任务 |
| S2-B-04 | 导入页（上传 + 批次结果） | 3h | B-01 | 页面 | 可上传并显示统计 |
| S2-B-05 | 通用组件（Loading/Error/Empty/DataTable） | 2h | — | 组件库 | 复用于各页 |
| S2-B-06 | 包列表页（筛选/分页/排序） | 3h | B-05 | 页面 | 筛选生效 |
| S2-B-07 | 包详情页 tabs 骨架 | 3h | B-05 | 页面 | Tab 切换正常 |
| S2-B-08 | 批次页 + 错误明细抽屉 | 2h | B-05 | 页面 | 错误可读 |
| S2-B-09 | 联调 + loading/error/空态处理 | 1.5h | A-07…A-10 | — | 4 页无 console error |
| S2-B-10 | 仪表盘数字卡（简版） | 1h | B-01 | 组件 | 数字正确 |
| S2-B-11 | 前端 README | 0.5h | — | 文档 | 他人可复现启动 |

### 共同（每人 1h）

| 任务编号 | 任务 | 预估 | 依赖 | 产出物 | 验证方式 |
|---|---|---|---|---|---|
| S2-X-01 | G2 验收、阶段记录、tag `s2` | 1h | 全部 | 记录 + tag | 逐项打勾 |
**工时合计：** A = 23h + 1h（共同验收）= 24h；B = 23h + 1h（共同验收）= 24h；共 48 人时。

## 5. 逐日日程

### D3（2026-12-13 周日）

| 时段 | 成员 A | 成员 B |
|---|---|---|
| 09:00–11:30 | S2-A-01 模型设计 + S2-A-02 init_db | S2-B-01 API client + TS 类型 |
| 11:30–12:00 | 与 B 对齐字段（15 分钟契约快会） | 同左 |
| 13:30–16:00 | S2-A-03 报告适配器 | S2-B-02 全局布局 |
| 16:00–18:00 | S2-A-04 元数据适配器 | S2-B-05 通用组件 |
| 19:00–21:00 | S2-A-05 校验器 | S2-B-03 任务页 |

**D3 退出条件：** 两个适配器能写入数据库；任务页可创建任务。

### D4（2026-12-14 周一）

| 时段 | 成员 A | 成员 B |
|---|---|---|
| 09:00–12:00 | S2-A-06 导入服务 | S2-B-04 导入页 |
| 13:30–16:00 | S2-A-07 任务 API + S2-A-08 检索 API | S2-B-06 包列表页 |
| 16:00–18:00 | S2-A-09 详情 API + S2-A-10 批次 API | S2-B-07 包详情页 |
| 19:00–21:00 | S2-A-11 幂等 | S2-B-08 批次页 |

**D4 退出条件：** 检索与详情 API 可用；前端列表与详情可显示真实数据。

### D5（2026-12-15 周二）

| 时段 | 成员 A | 成员 B |
|---|---|---|
| 09:00–11:00 | S2-A-12 后端测试 | S2-B-09 联调 |
| 11:00–12:00 | S2-A-13 OpenAPI + CI | 与 A 比对字段 |
| 13:30–15:00 | S2-A-14 性能基线 | S2-B-10 仪表盘简版 |
| 15:00–16:30 | 修缺陷 / 补测试 | S2-B-11 前端 README |
| 16:30–18:00 | S2-X-01：G2 验收、阶段记录、tag `s2`（共同） | 同左 |

## 6. 交付物清单

| 类别 | 交付物 | 位置 |
|---|---|---|
| 后端 | 模型、初始化脚本、适配器、校验器、导入服务、任务/检索/详情/批次 API | `backend/app/` |
| 前端 | 任务页、导入页、包列表页、包详情骨架、批次页、仪表盘简版 | `frontend/src/pages/` |
| 测试 | API 测试 ≥ 12；CI 配置 | `backend/tests/`、`.gitlab-ci.yml` |
| 文档 | OpenAPI 导出、S2 性能基线、设计文档 3/4/5/9 章 | `docs/api/`、`docs/reports/` |
| 数据 | 5 000 包性能数据集生成脚本 | `backend/scripts/seed_perf.py` |

## 7. 技术要点与实现提示

### 7.1 数据库约束（核心 DDL 要点）

```sql
-- 包身份：不得只用包名（ADR-002）
UNIQUE (task_id, name, epoch, version, release, arch, repository)
INDEX idx_pkg_task_name (task_id, name)
INDEX idx_pkg_task_arch (task_id, architecture)

-- 依赖边
UNIQUE (source_package_id, dependency_name, relation, version, dependency_type)
INDEX idx_dep_source (source_package_id)
INDEX idx_dep_target (dependency_name)
```

### 7.2 导入结果结构

```python
@dataclass
class ImportResult:
    total: int
    created: int
    skipped: int
    failed: int
    batch_id: str
    errors: list[dict]  # {row, field, reason, raw}
```

- 单批次一个事务：整批失败回滚；行级失败记录但不中断（NFR-R1）。
- 批次记录保留 `source_filename`、`content_hash`、`imported_at`、`source_type`、`task_id`。

### 7.3 幂等键

```text
dedup_key = sha1(task_id + source_type + content_hash)
```

已存在则返回原批次结果：`created=0, skipped=total`（NFR-R2）。

### 7.4 检索实现

- 首期 `LIKE '%q%'`，不引入全文索引。
- **强制 `task_id` 过滤**（FR-1.4），禁止跨任务查询。
- 排序白名单：`name`、`version`、`architecture`、`created_at`；禁止拼接用户输入。
- 分页返回统一结构：`{items, total, page, size}`，保证无重复无遗漏（FR-3.3）。

### 7.5 前后端契约校验

- A 导出 OpenAPI 后，B 用脚本或人工逐字段比对 TS 类型。
- 不一致时**以契约为准改代码**；确需改契约则新增 ADR 并双方同步。

### 7.6 性能数据规范（NFR-T3）

必须记录：数据规模、硬件（CPU/内存）、Python/依赖版本、测量方法、p50/p95/最大值。禁止只写"很快"。

## 8. 测试计划（本阶段测试用例）

| 用例编号 | 名称 | 断言要点 |
|---|---|---|
| T-S2-01 | `test_task_create_validation` | 缺必填字段返回 422 且指明字段 |
| T-S2-02 | `test_task_create_duplicate_name` | 重名返回 409 |
| T-S2-03 | `test_task_detail_stats` | 详情统计与库中数据一致 |
| T-S2-04 | `test_task_isolation` | 任务 A 不可见任务 B 数据 |
| T-S2-05 | `test_import_report_success` | 计数与源文件一致 |
| T-S2-06 | `test_import_report_partial_failure` | 5% 坏记录时 failed 计数正确、成功行入库 |
| T-S2-07 | `test_import_report_bad_format` | 非 JSON/超限返回 415/413 |
| T-S2-08 | `test_import_packages_bulk` | 500 包 < 60s，包/依赖数一致 |
| T-S2-09 | `test_import_idempotent_skipped` | 二次导入 created=0，行数不变 |
| T-S2-10 | `test_import_batch_record` | 批次含文件名/哈希/时间/来源 |
| T-S2-11 | `test_unresolved_dependency_marked` | 解析失败依赖标 unresolved 并保留原文 |
| T-S2-12 | `test_severity_mapping_raw_kept` | 映射后保留 raw_severity/evidence |
| T-S2-13 | `test_validation_bad_version` | 版本格式错误记失败且可解释 |
| T-S2-14 | `test_package_search_by_name` | 模糊检索命中预期包 |
| T-S2-15 | `test_package_search_filter_arch_repo` | 组合过滤结果正确 |
| T-S2-16 | `test_package_search_pagination_stable` | 分页无重复无遗漏 |
| T-S2-17 | `test_package_detail_404` | 不存在返回 404 与统一错误体 |
| T-S2-18 | `test_package_detail_counts` | 依赖/反向依赖/问题计数正确 |
| T-S2-19 | `test_package_identity_dedup` | 同名不同版本不被合并 |
| T-S2-20 | `test_error_response_format` | 所有错误符合 `{error:{code,message,details}}` |

## 9. 验收标准（Gate G2）

| 编号 | 验收项 | 验证方式（可执行） | 通过标准 |
|---|---|---|---|
| G2-1 | 报告导入 | 上传固定样例，看批次摘要 | 成功率 ≥ 95%；失败行含 `{row, field, reason}` |
| G2-2 | 包元数据导入 | 上传 500+ 包样例并计时 | 60s 内；包/依赖数量与源文件一致 |
| G2-3 | 导入幂等 | `pytest tests/api/test_import.py::test_import_idempotent_skipped -q` | 第二次 `skipped`，行数不变 |
| G2-4 | 检索正确性 | `pytest tests/api/test_package_search*.py -q` + 抽样核对 | 过滤与分页结果与预期一致 |
| G2-5 | 详情完整性 | 打开任一包详情 | 元数据、依赖数、反向依赖数、问题数、来源批次齐全 |
| G2-6 | 性能基线 | `python backend/scripts/perf_check.py --packages 5000` | 检索 p95 < 300ms（记录硬件与版本） |
| G2-7 | 前端可用 | 浏览器走查 4 页 | 可用、无 console error、错误态有提示 |
| G2-8 | 工程质量 | `pytest -q` + GitLab CI | 测试 ≥ 20 全绿；CI 通过；提交信息规范 |

### 门禁决策规则

- **G2-2 未过：** 缩到最小字段集（name/version/arch/requires），保证可查询。
- **G2-4 未过：** 冻结检索为「精确名称 + 架构过滤」，模糊搜索延后。
- **G2-7 未过：** 前端降级为静态页 + 表格。
- **G2-1 未过：** 当场定位，不允许带病进入 S3（导入是 MVP 第一环）。

## 10. 风险与应对

| 风险 | 表现 | 应对 | 触发即执行 |
|---|---|---|---|
| 报告字段嵌套复杂 | 适配器膨胀 | 只映射 MVP 必需字段，其余进 evidence | 随时 |
| 导入慢 | 500 包 > 60s | `bulk_save_objects`、关闭逐行 flush | D4 |
| 前后端字段不一致 | 联调返工 | D5 前导出 OpenAPI 比对一次 | D4 18:00 |
| Python 3.14 依赖问题 | pytest 跑不了 | Docker `python:3.12` 跑测试与 CI | D3 |
| 前端拖期 | D5 仍有页不可用 | 优先保证导入/列表/详情 | D5 12:00 |

## 11. 阶段结束记录（D5 结束时填写）

### 11.1 完成情况

- Must 项完成：__ / 9（M-1…M-9）
- Should 项完成：__ / 4
- 未完成项及原因：

### 11.2 数据与接口

- 导入样例规模：报告 __ 条问题；包 __ 个 / 依赖 __ 条
- 实际解析成功率：__%；未解析依赖占比：__%
- 检索 p95：__ms（规模 __ 包，硬件 __）
- 契约变更（ADR 编号）：__

### 11.3 偏差与熔断

- 实际工时 vs 计划：A __h / B __h
- 与原计划偏差：
- 是否触发熔断：是 / 否；范围调整：

### 11.4 评审结论

- G2 是否通过：是 / 否
- 未通过项与补救：
- 带入 S3 的遗留问题（按优先级）：

### 11.5 提交记录

| 成员 | 提交数 | 主要提交 |
|---|---|---|
| A | | |
| B | | |

- Tag：`s2`
- 记录人 / 日期：