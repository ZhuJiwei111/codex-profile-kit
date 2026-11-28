# 模型配置读取

模型名称、别名、CodeBuddy model ID、默认单个 worker 和默认讨论成员统一维护在远端 dev 的 `config/cli-models.json`。在对应模型条目修改 `api_id` 更新接口 ID，修改布尔字段 `discussion_default` 控制默认讨论参与；缺省为不参与。`default` 只选择默认单个 worker，不代替讨论名单。停用默认参与仍允许用户明确点名调用。

每次新委派读取一次当前配置，沿同次读取选择成员和 model ID；先独立分析再讨论的方式由主 skill 维护。模型名称与数量不在本 skill 复制，不从旧消息或历史调用恢复名单。明确指定模型或人数优先；点名 GPT 仍使用原生 GPT。

- 远端：从 dev 根运行 `python3 devtools/cli_models.py --discussion` 获取默认讨论成员，`--resolve <别名>` 获取单个模型；不带选择参数查看完整配置。已有 `run_cli_worker.py` 从同一配置解析显式角色，仍可调用默认未参与讨论的模型。
- 本地：读取器部署位置见 HOST_LOCAL。运行 `python3 <读取器> --project <本地项目目录> --discussion` 或 `--resolve <别名>`，通过该项目已有 `.local` 连接读取远端同一配置；`--target` 可选择登记目标，默认沿共享默认目标及项目工作目录。随后在本地使用解析出的 `api_id` 调用本机原生 CodeBuddy，保持本地任务及材料在本地。

本地只部署读取器，不保存第二份模型配置；连接失败、配置无效或无默认成员时明确报告，不以旧名单兜底或改用其他模型。修改配置影响新委派，不改变已启动 worker 的模型。平台读取器实现与部署说明归 dev README。
