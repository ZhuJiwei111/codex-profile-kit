# Codex Profile Kit

这是个人 Codex 配置的机器无关权威源。永久流向只有：

```text
portable Git working tree → current host CODEX_HOME
```

active profile 不是反向导出源。

## 管理范围

- `profile/`：按目标相对路径保存 `AGENTS.md`、一个启用的 Conda base hook（计时器守卫已解除注册；旧 runner 暂留至新会话确认） 和 personal
  skills，以及固定版本、经审查的第三方 skills。
- `profile-manifest.toml`：列出受管 file/tree 和经过审阅的精确退役
  file/tree；除这些退役项外，相邻的外部 skill、plugin cache 和未列出文件不受
  影响。
- `personal.config.toml`：只投影脚本内显式允许的配置叶子键。
- `profile/hooks.json`：以占位符保存机器无关 wiring；同步时把运行
  `profile_sync.py` 的 Python 和目标 hook 脚本都渲染为绝对路径，并同时生成
  POSIX `command` 与 Windows `commandWindows`。
- `HOST_LOCAL.template.md`：当前主机事实模板。实际文件只保存在
  `~/.codex/HOST_LOCAL.md`，不得包含秘密；普通任务和监控只读。
- `external-overlays/`：记录经审阅的第三方 skill 本地补丁与精确上游 revision；
  不由 profile sync 自动安装或部署。
- `third-party/`：记录由 profile 直接管理的第三方内容的上游版本、导入范围和
  许可证；实际部署内容仍位于 `profile/` 并由 manifest 精确列出。
- `archive/`：保留本次重构前的旧实现，不部署到 active profile。

仓库不管理 live `memories/MEMORY.md`、`model`、`model_reasoning_effort`、`service_tier`、
`memories.generate_memories`、
`HOST_LOCAL.md`、连接合同、credentials、auth/session/history、trust、cache、
其他插件的安装与认证、全局 MCP 配置、sandbox、TUI、项目配置和其他未列出的 `config.toml`
键。默认模型、推理强度、服务等级与记忆生成开关由 App／当前主机管理；
同步和失败回滚均保留其已有值，缺省时也不补写。读取已有记忆的
`memories.use_memories` 仍属于 portable 偏好。同步器启动配置 API 时不临时
修改这些主机设置。

## 日常维护与定向部署

需要 Python 3.11+、当前 Codex CLI，以及 `HOST_LOCAL.md` 中记录的主机 Python
环境。先把该主机的准确解释器设为 `PROFILE_PYTHON`，并在同一轮
`preview/apply/check` 中保持不变。日常 skill 或 AGENTS 修改使用 manifest 的精确
条目，只部署本次已授权的范围：

```bash
PROFILE_PYTHON=/absolute/path/from/HOST_LOCAL
"$PROFILE_PYTHON" scripts/profile_sync.py preview --path skills/personal-project-journal
"$PROFILE_PYTHON" scripts/profile_sync.py apply --path skills/personal-project-journal
"$PROFILE_PYTHON" scripts/profile_sync.py check --path skills/personal-project-journal
```

`--path` 可重复，接受经审阅的未提交源，仅处理选中的文件或树，不触碰配置叶子和
插件。局部部署不要求为此提交 Git；暂存、提交、推送和 PR 分别沿用户授权处理。

修改受管 skill 前，先比较相关源文件与安装副本，辨明已有差异和其他任务改动；
部署前核对同参数 preview，避免覆盖来源不明的 active 编辑。用户明确要求恢复的
精确 active 改动可审阅后回写源，不因此批量反向导出。未受管的外部 skill 仍沿其
原维护源处理。

## 同步行为与退役

- `preview`：显示解析后的官方 `$CODEX_HOME`、hook runtime 和精确
  add/change/delete，存在 drift 仍返回 0。
- `check`：完全一致才返回 0。
- `apply`：使用非阻塞的跨平台部署锁覆盖备份、写入、校验与回滚；有变更时建立
  `${CODEX_HOME}.profile-sync-backups/<timestamp>/`，逐 leaf 原子替换，配置最后
  通过 `config/batchWrite` 写入，随后检查；失败时尽力恢复本批已改目标。定向模式
  不写配置；完整发布另有下述 Git 状态要求。
- manifest 中的精确退役项会显示为 `DELETE`，并与普通变更一样先进入上述备份；
  删除整个受管入口需从受管清单移到对应退役清单，并移除源文件，单删源目录不表达
  退役。`--path` 同样接受精确退役项。仍列在 manifest 中的受管目录按整树同步，
  仅安装副本里存在的文件也会列为 `DELETE`，部署前核对这些路径。

脚本不提供 target override、active→repo export、Git 写操作、JSON 输出、备份清理
或永久远程 fan-out。备份和部署锁文件不会自动删除。

## 完整发布与插件更新

用户要求完整发布时，使用不带 `--path` 的 `preview/apply/check`。完整 `apply`
要求干净、已提交且具有有效 `HEAD` 的工作树；先验证和审阅精确 diff，仅在已有 Git
授权时提交本次文件。没有相应授权时仍可完成已授权的定向部署，不代为提交。
从 GitHub 更新须先检查本地改动，接受明确、无冲突的版本后再部署；推送另需授权且
不使用 force。

不带 `--path` 的操作默认还调用 `plugin_sync.py`；`--profile-only` 排除插件。
插件同步仅管理本仓库的 `profile-kit` marketplace、`personal-long-job-supervisor@profile-kit`
和精确退役项 `personal-long-job-supervisor@personal`，通过官方 Codex CLI 安装并
验证新版本后才移除旧 selector。其他插件、marketplace、认证和 trust 不在范围内；
同名 marketplace 指向不同根时先解决归属，不能直接覆盖。已有消费者（如 DSH
长作业桥）引用具体安装版本时，更新需核对其实际入口，不能直接删除仍被使用的 cache。

修改配置所有权时，同步调整受管键、portable 值、说明及保留行为检查，不通过改动
主机自有值来让 check 通过。

## 验证

```bash
PYTHONDONTWRITEBYTECODE=1 \
  "$PROFILE_PYTHON" \
  -m unittest discover -s tests -p 'test_*.py'
```

Hook definition 改变后，现有 task 仍可能使用启动时加载的旧 definition。先部署新
definition 和 runner，在 fresh task 中通过 `/hooks` 审阅 trust 并做 dispatch
检查，再删除仍被旧 task 使用的 runner。Profile sync 不复制或修改 trust state。

插件源码、版本、skill 或 MCP 接线改变时，验证相关实现后安装；安装任务结束后，
在后续新会话中核对实际加载的 skill 与 MCP 目录。安装任务尚未结束时创建的会话
可能继承旧目录，不能作为刷新验收。

交付说明本次实质变化、部署范围、检查结果及仍影响使用的未验证项；发生替换或退役时
给出备份位置。部署与 Git 提交、插件安装及实际加载分别报告。
