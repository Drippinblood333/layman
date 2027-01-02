# Layman for WorkBuddy

按 [WorkBuddy 技能规范](https://open.workbuddy.cn/en/docs/skill)打包。仅提供规划、提示词和模型建议，无法切换 WorkBuddy 的模型或推理强度。截至 2027-01-02，尚未在真实 WorkBuddy 中安装或测试。

从仓库根目录运行以下命令。压缩包根目录应直接包含 `SKILL.md`。

From the repository root, create a ZIP with `SKILL.md` at its root, as specified in the [WorkBuddy skill guide](https://open.workbuddy.cn/en/docs/skill).

```sh
zip -j layman.zip portable/workbuddy/layman/SKILL.md
```

在 WorkBuddy 中依次选择 **Experts·Skills·Connectors > Skills > Add Skill**，上传本地文件 `layman.zip`。可试问：“我想做一个记餐小工具，请给我第一步和验收方法。”

In WorkBuddy, open **Experts·Skills·Connectors > Skills > Add Skill** and [upload the local package](https://www.tencentcloud.com/document/product/1316/84533) `layman.zip`. Try “Plan the first step for a meal tracker and tell me how to check it.”

The skill provides plans, prompts and recommendations only. It cannot switch WorkBuddy's model or reasoning effort. As of 2027-01-02, it has not been installed or tested in real WorkBuddy.
