# 把项目决定交给架构技能

AGE 提供权限、真实需求、成功对照和反例。沿用项目选定的主流程，按当前任务读取一份技能。检验来源不等于加载正文，文件可读也不证明启用了宿主插件。

## 选择版本

1. 项目明确的版本、锁、定制来源及校验算法优先。先核实项目约定与实际发现位置。遇到多个无法区分的同名实现先说明差异。不能擅自替换定制、安装、更新或绕过项目锁。
2. 无项目指定版本时使用[内置依赖锁](arch-model.lock.json)。它与本发行包技能根的 `arch-skills.lock.json` 内容一致。两者同在时比对，不一致就报告。宿主只投放技能子目录、缺根锁时可用内置锁，明确核验依据。优先核对实际发现的适配版，`version`、`path`、`sha256`、`resources`、`licenseSha256` 描述本地包。`upstreamVersion`、`revision`、`upstreamPath`、`upstreamSha256` 单独描述上游原件。路径分别从技能根与上游源码根计算。两个摘要不可互换。
3. 只有上游副本时按固定版本、名称及原件摘要核验。无本地来源且允许联网时才取 `rawBase/revision/upstreamPath`，不上传项目材料。原件按其自身能力工作，不把本地 CLI 适配能力归给上游。已发现的文件内容不符、来源模糊或缺失依赖时停止该项并说明原因，继续独立的 AGE 判断。严禁遇到错版悄悄换源。

本发行包的文本摘要算法为 UTF-8 严格解码，仅把 CRLF 转成 LF，重新编码后取 SHA-256。保留 BOM、末尾换行、空格和其他内容。也可读取固定提交的 `git cat-file blob REV:PATH` 原始内容再按此算法计算。Git 对象 ID 不能直接作为内容 SHA-256。项目明确要求逐字节核验时按项目规则。

### 核对发现对象

先从宿主清单或加载记录取得**本次所选架构技能**的 `SKILL.md` 路径，保留目录联接或软链所在的逻辑路径。用[只读校验工具](../scripts/verify_arch.py)传入该路径。下面从 `age-attractors` 目录执行，替换大写占位符，按需选一条。

```text
python -B scripts/verify_arch.py age-arch-modeling --entry MODELING_SKILL_MD
python -B scripts/verify_arch.py age-arch-evolve --entry EVOLVE_SKILL_MD --root HOST_SKILLS_ROOT
python -B scripts/verify_arch.py age-arch-modeling --root HOST_SKILLS_ROOT
python -B scripts/verify_arch.py age-arch-modeling --upstream SOURCE_ROOT
```

`--entry` 从 `<宿主技能根>/<名称>/SKILL.md` 定位本次技能和根锁。若拿到的是解链后的路径，另传宿主原始 `--root`，同时核对入口文件及所属技能目录。两条路径各自带有根锁时均须匹配。只传技能名会停止，不能从校验器的缓存猜测相邻技能。

对照输出的 `entry`、`path`、`resolvedPath` 和宿主记录，确认同一个包及其配套资源。`name` 是本次请求的 AGE 技能名，`declaredName` 是实际核验的文件头名称。`--entry` 要求两者一致。只传 `--root` 仅证明指定目录的内容，`--upstream` 按锁中 `upstreamPath` 核验保留原名的上游原件。无法确认宿主实际选择时报告“发现对象未核实”，不得拿另一份通过的副本放行。

脚本只核对本发行包的默认锁，不能代验任意项目锁。Python 不可用时按上文核验。通过后读取刚核验的入口及本阶段相关参考，按实际来源报告版本。入口或指向变化须重新核验。

完整制包时用 `python -B scripts/verify_arch.py --release RELEASE_SKILLS_ROOT` 核对根锁、内置锁、单包锁内部摘要、技能文件及两包共用的 `references/diagrams.md`。单独使用时只核对当前包。

## 选择入口

审图、建模或终审实现用 `age-arch-modeling`。需要推演目标、治理双写或比较迁移方案用 `age-arch-evolve`。两者可以各自使用。

沿项目导航确认权限和唯一图根，按选中技能的图规执行。评审直接报告结论、依据和缺口。图有变更就实际解析、渲染并检查引用。涉及迁移时核实人工批准的目标、版本和范围。
