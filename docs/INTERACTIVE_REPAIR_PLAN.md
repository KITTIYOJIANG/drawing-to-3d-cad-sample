# 交互式工程图修复页面：信息架构与实施计划

> 方案稿，2026-11-29。此文档用于评审；页面、OCR、自动修复和数据库行为尚未按本方案实现。

## 产品边界

目标是把当前“图片需要补充工程信息”的静态提示，改为能定位问题、解释影响、记录用户决定、预览修订结果并重新校验的工作台。**接受建议不等于接受系统猜测的尺寸。** 关键尺寸没有可核验证据时，用户必须手动补充来源或转人工；开放问题未解决前，不能进入 STEP 建模、报价或扣费。

## 页面信息架构

| 区域 | 内容与行为 |
| --- | --- |
| 顶栏 | 文件名、格式、单位、图纸版本、当前状态（待修复 / 待复核 / 可生成候选模型）和“查看原图”。 |
| 左侧原图 | PDF 页、DXF 视图或截图的原始预览；缩放、平移、页/视图切换。问题用编号框或批注点标注；点击标记聚焦右侧问题。原图保持只读。 |
| 右侧问题列表 | 按“必须补充、冲突、当前不支持、建议补充”筛选；每条显示标题、级别、页/视图/坐标位置、建模影响、建议修法、证据与操作按钮。点击条目同步高亮原图。 |
| 修订面板 | 原始值、用户确认值、单位、证据来源、修改者和影响的几何特征。只编辑结构化参数与建议层，不改原始文件。 |
| 底部修订版预览 | 左右对比“原始图纸”与“建议修订版”；用不同颜色显示接受、手动修改、仍未解决的内容，列出 Engineering IR 差异。可导出修订清单。 |
| 固定操作栏 | 未解决关键问题数量、保存状态、“重新检查”“提交人工复核”“继续建模”。只有校验通过才启用最后一项。 |

移动端把原图、问题列表、修订预览依次堆叠；点击问题自动滚动到对应标记。若系统没有可靠的位置证据，问题标为“位置未确认”，只在列表中说明，**不伪造图上标记**。

## 前端交互

1. 上传 PDF/DXF 或粘贴图片，立即展示原图与“正在分析”阶段。解析结果每条附带来源证据和定位置信度。
2. 选中问题时，原图定位到页/视图/框，右侧展开“为什么影响建模”和“建议怎么修”。冲突标注并排显示两个来源值。
3. **接受建议**只适用于有明确证据的格式归一化、单位换算或确定性推导；系统写入结构化参数草稿，并显示修改前后。对缺失厚度、孔位、槽深等，按钮引导到手动填写和证据确认，不能一键填猜测值。
4. **手动修改**要求输入数值、单位、所依据的视图/标注和确认者；实时校验范围、依赖关系和与其他视图的冲突。
5. **暂不处理**保留问题。建议项可暂缓；必须补充、冲突或不支持项仍阻止建模。**提交人工复核**保存当前版本与问题清单，退出自动生成流程。
6. 每次动作保存后产生新修订号，更新“修订版输入预览”，重新运行受影响的规则。若另一个设备已修改同一修订，要求用户刷新并比较差异。

```mermaid
flowchart LR
  A[上传与原图预览] --> B[定位问题与证据]
  B --> C[接受确定性建议或手动补充]
  C --> D[修订版预览]
  D --> E[重新校验]
  E -->|仍有关键问题| B
  E -->|信息完整且几何一致| F[候选建模与输出验证]
  B --> G[提交人工复核]
```

## 关键校验规则

| 类别 | 进入建模前的最低条件 |
| --- | --- |
| 外形尺寸与单位 | 长、宽、高/厚度及单位明确；标注、矢量外轮廓和修订值一致。不可由图片像素比例擅自换算实物尺寸。 |
| 厚度与深度 | 板厚、盲孔/盲槽/盲腔深度及基准面明确；深度不得越过实体或产生无意贯穿。 |
| 孔位 | 孔径、数量、中心坐标、基准与视图对应明确；与边界和其他特征没有未解决的碰撞。 |
| 槽 | 槽型、总长/半径、宽度、中心或圆心、角度、贯穿/盲槽及深度明确；图中轮廓与标注一致。 |
| 多视图关系 | 正视、侧视、俯视的基准方向、隐藏线含义和同一特征映射可确认。不能确认时保留阻塞问题。 |
| 不支持几何与公差 | 未实现的特征不能静默删除；公差、配合、螺纹等需要人工核实或明确排除在交付范围之外。 |

## 后端数据结构

现有 Engineering IR 继续承载基准、草图和特征图。新增独立的证据、问题、建议、修订和决策事件；所有对象有版本化 ID。示例字段如下（非最终 API 合同）：

```ts
type Evidence = {
  id: string; sourceSha256: string; page: number; viewId?: string;
  kind: 'text' | 'dimension_line' | 'vector' | 'raster_ocr' | 'user';
  rawText?: string; bboxNormalized?: [number, number, number, number];
  confidence: number; extractorVersion: string;
};
type RepairIssue = {
  id: string; ruleCode: string; severity: 'required' | 'recommended' | 'conflict' | 'unsupported';
  title: string; location?: {page: number; viewId?: string; bboxNormalized?: [number, number, number, number]};
  evidenceIds: string[]; whyBlocked: string; recommendation: string;
  affectedFeatureIds: string[]; state: 'open' | 'resolved' | 'deferred' | 'review_requested';
};
type ProposedChange = {
  issueId: string; fieldPath: string; previousValue: unknown; proposedValue: unknown;
  units?: string; basisEvidenceIds: string[];
  mode: 'deterministic' | 'user_value'; requiresExplicitConfirmation: boolean;
};
type DrawingRevision = {
  id: string; sourceSha256: string; parentRevisionId?: string; irVersion: string;
  structuredParameters: object; appliedChangeIds: string[]; unresolvedIssueIds: string[];
  createdAt: string;
};
type DecisionEvent = {
  id: string; sessionId: string; issueId: string; action: 'accept' | 'edit' | 'defer' | 'request_review';
  beforeRevisionId: string; afterRevisionId: string; actorId: string;
  valueBefore?: unknown; valueAfter?: unknown; evidenceIds: string[]; createdAt: string;
};
```

服务端校验用户操作，客户端不能任意提交 JSON Patch 改写 Engineering IR。建议操作要求修订号、幂等键和字段白名单；冲突返回 409。事件日志追加写入，记录规则与模型版本，便于追溯，但训练数据导出应去标识化、遵循明确保留期限，不能把客户图纸或邮箱直接写入分析日志。

拟新增 `/api/repair/sessions`、`/issues`、`/decisions`、`/revisions/{id}/preview`、`/revalidate` 和 `/submit-review`。只有 `revalidate` 返回 `ready_for_candidate_cad`，并确认所有阻塞项已解决、来源证据完整、矢量/视图校验通过，才能调用现有建模任务。`unsupported` 和冲突未消除时只能人工复核。

## 分阶段开发与验收

| 阶段 | 实施内容 | 验收门槛 |
| --- | --- | --- |
| 0. 证据与规则基线 | 给现有 PDF/DXF 文本、尺寸和矢量实体建立页/视图坐标与证据 ID；冻结 20 例及新增回归。 | 能把每条可定位问题追溯到原图；无法定位的明确显示“位置未确认”。旧正例和拒绝例不退化。 |
| 1. 只读修图工作台 | 原图预览、编号标记、问题筛选、解释和建议；先接入已有结构化 PDF/DXF 规则。 | 标记与列表双向定位；缺失/冲突/不支持不会被隐藏；中文和英文均可理解。 |
| 2. 决策与修订 | 接受确定性建议、手动输入、暂缓、人工复核；不可变原图、修订预览、追加事件日志。 | 每次操作可回放和撤销为新修订；关键缺失不能靠点击“接受”绕过。 |
| 3. 重新校验与 CAD 闸门 | 受影响规则重算、Engineering IR 更新、输出前审查和现有 CadQuery 验证接入。 | 只有无阻塞问题的修订版可建模；用独立 STEP、反向投影和异常图纸证明不会静默漏特征。 |
| 4. 位图辅助识别 | 在单独评测集上加入 OCR、视图分割和候选标注定位；低置信度转手动确认。 | 对截图逐项报告识别率与误判率；不得仅因识别出数字就生成 STEP。 |
| 5. 运营与发布 | 访问控制、隐私保留/删除、人工复核队列、成本和失败率监控。 | 部署环境复测、未解决关键问题零放行、无真实收费前完成支付与退款审查。 |

**首个可交付版本建议覆盖阶段 0–3 的结构化 PDF/DXF。** 截图先使用同一修图界面展示原图和需要人工补充的项目；OCR 和多视图语义确认达到独立测试门槛后再放开截图建模。
