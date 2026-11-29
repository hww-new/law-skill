# hermes-skill

个人维护的 [Hermes Agent](https://hermes-agent.nousresearch.com/docs) 技能库。

每个技能是一个独立目录，内含 `SKILL.md`（带 YAML frontmatter）与 `references/` 参考文件，遵循 Hermes 技能规范，可直接安装或克隆使用。

## 技能列表

| 技能 | 说明 | 触发场景 |
|---|---|---|
| [`procuratorial-documents`](skills/procuratorial-documents/) | 中国检察文书起草与审校（起诉书、刑事抗诉书、不起诉决定书、批准逮捕决定书、立案决定书、公诉意见书、量刑建议书、检察建议书、出庭三提纲） | 写检察文书、审校检察文书初稿、判断某类文书该写哪些要素 |

## 安装

### 方式一：Hermes 命令行

```bash
hermes skills install hww-new/hermes-skill/procuratorial-documents
```

也可以先用 `inspect` 预览，不安装：

```bash
hermes skills inspect hww-new/hermes-skill/procuratorial-documents
```

本仓库已被 [skills.sh](https://skills.sh/hww-new/hermes-skill/procuratorial-documents) 索引，可直接在 Hermes 里 `hermes skills search 检察` 找到。

### 方式二：手动复制

```bash
git clone https://github.com/hww-new/hermes-skill.git
cp -r hermes-skill/skills/procuratorial-documents ~/.hermes/skills/productivity/
```

Windows 下的 Hermes 技能目录通常是：

```
%LOCALAPPDATA%\hermes\skills\<category>\<skill-name>\
```

复制后无需重启，下次会话自动加载。

## 目录结构

```
hermes-skill/
├─ README.md
├─ LICENSE
├─ .gitignore
└─ skills/
   └─ procuratorial-documents/
      ├─ SKILL.md              # 入口：触发条件、写作流程、通用规则、自检清单
      └─ references/           # 按文书类型拆分的操作手册
         ├─ 02-起诉书.md
         ├─ 03-刑事抗诉书.md
         ├─ 04-不起诉决定书.md
         ├─ 05-立案与批捕.md
         ├─ 06-常见错误清单.md
         ├─ 07-法条对照与时效.md
         ├─ 08-公诉意见书与量刑建议书.md
         ├─ 09-检察建议书.md
         └─ 10-出庭三提纲.md
```

编号从 02 开始，是为后续补充「法律文书概述」「写作基本要求」等通用章节预留位置。

## 使用示例

在 Hermes 会话中直接说：

- 「用检察文书 skill 帮我写一份起诉书，案情是……」
- 「这段起诉书初稿按 skill 审一遍」
- 「不起诉决定书的说理部分怎么写？」
- 「帮我做本案的讯问提纲和答辩提纲」

技能会按触发条件自动加载，也可显式指定 `skill_view(name='procuratorial-documents')`。

## 设计原则

1. **方法优先于条文**。每个参考文件给出的是可执行的步骤、要素清单与判断规则，而不是法条堆砌。
2. **固定用语单独标注**。法律文书大量句子不可改写，这些部分在文件中以「固定表述」明确标出。
3. **常见错误前置**。`06-常见错误清单.md` 按问题类型分组，审校时逐条对照，比通读讲解更高效。
4. **法条时效独立成篇**。`07-法条对照与时效.md` 专门处理「书中条号 → 现行条号」的映射，避免引用失效条文。

## 免责声明

- 本库内容为**写作方法与格式规范**的整理，不构成法律意见，不能替代执业律师或检察官的专业判断。
- 法律法规与文书格式会修订。**任何引用前必须核对现行有效条文**，以最高人民检察院发布的最新《人民检察院刑事诉讼格式样本》及本院案管部门模板为准。
- 书中部分内容依据 2012 年《刑事诉讼法》，现行版本为 2018 年修正版，条号已整体后移，务必按 `references/07-法条对照与时效.md` 核对。

## License

[MIT](LICENSE)
