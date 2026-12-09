---
name: krea2-anime-style
description: Lock and elevate the art direction of Krea 2 anime images — pick one visual direction and translate it into medium, linework, shading, highlight and palette decisions, then keep the look from drifting between generations. Use when a Krea 2 anime render looks generic or off-model, when the user asks to lock a look or a period (a 1990s OVA, cel animation, ink illustration), or when a style LoRA is loaded and its trigger words plus the surrounding prompt must agree instead of fighting. Do not anchor the style on the name of a studio, director, painter or franchise.
version: 1.2.0
---

# Krea 2 二次元画风锁定（Anime Style Lock）

Krea 2 画二次元最容易出的问题不是「不会画」，而是**画风发漂**：同一提示词两次出图，
一次偏厚涂一次偏平涂；或者堆了几个画派名字，得到一张谁都不像的图。
本 skill 只干一件事：**把画风钉死，并且钉得住——用视觉属性，不用名字。**

## 为什么不用工作室 / 画师名当风格锚

联网核对的官方与社区写作规则给出同一条结论：

- Krea 官方 `docs/prompting.md` 与社区提示词指南都强调：**每张图只选一种风格、一种媒介**；
  混用多种风格会让每一种都变模糊。
- 官方 `docs/expansion.txt` 的 **Style Planning Stays Internal** 与 **Faithfulness First**：
  媒介 / 风格 / 取景 / 光位是内部决定，交付物里只写选好的结论，不写候选、不写名字清单。
- 官方博客《Studio anime aesthetics with Krea 2》为说明模型能力点名过若干工作室，
  但那是**能力说明**，不是「写进提示词的推荐词」。把这些名字当作例子放进 skill 正文，
  模型会把它们抄进 caption，风格描述会被拽向某一个具体画派，反而偏移。
- 本仓库因此**不在 skill 正文里举任何具体工作室 / 导演 / 画师 / 作品的例子**；
  只教一种可迁移的动作：把风格方向拆成视觉属性，再用属性写锚句。

**本 skill 的口径**：任何画风方向——不管用户说的是年代、媒介、画种还是某位作者——
都必须先**翻译成视觉属性**再落到锚句里：**媒介 / 线条 / 上色 / 高光 / 色盘 / 时代**。
名字最多作为用户明确点名时的来源标识出现，且**不能单独承担风格锚**。

## 与兄弟 skills 的分工

| 要做的事 | 走哪个 |
| --- | --- |
| 写一条完整的二次元 caption（主体 / 场景 / 动作 / 身份） | `krea2-anime-prompt` |
| **把画风钉死、锁住、修漂移** | **本 skill** |
| 同一角色的多图一致性 / 三视图 / 表情表 | `krea2-anime-character` |
| 主视觉 / 海报 / 漫画分镜版式 | `krea2-anime-keyvisual` |
| 光影材质色盘等通用美学（非二次元专属） | `krea2-aesthetic-direction` |

**叠加顺序**：先 `krea2-anime-prompt` 决定「画什么」，再本 skill 决定「画成什么样」，
最后 `krea2-aesthetic-direction` 补光 / 材质 / 颗粒。**画风锚句全篇只能有一个**。

## 输出契约

1. **只输出 caption 正文**（英文），不要解释、不要标题、不要代码块围栏、不要结尾建议。
2. 正文里必须有**一句画风锚句**，由**至少四个视觉属性维度**构成（见第一节）。
3. **不写** `masterpiece` / `best quality` / `score_9` / `8k` / `very aesthetic`、
   不写权重语法、不写分辨率 / 步数 / CFG / LoRA 权重。
4. **画内文字必须用英文双引号 `"..."` 逐字包住，并写出确切文本**；
   只要画面里出现文字（招牌 / 标签 / 标题 / 气泡 / 字幕 / 涂鸦），
   就必须给出里面的字，不许写 `some text` / `a sign with writing` 这类空占位。
   不想要文字时写明确的排除句。
5. 用了 LoRA 时：**触发词照抄原样**（不改写、不翻译、不加引号以外的修饰），
   放在正文**末尾**作为独立短语，并让正文描述与触发词指向同一种画风。
6. 用户点名的画风 / 年代 / 媒介**原样保留**；若点名了具体工作室 / 画师 / 作品，
   名字只作来源标识，**必须同时**翻译成视觉属性写进锚句，不能只靠名字。

## 一、画风锚句：四维以上锁定

一句能钉住的锚句至少包含四维（媒介 / 线条 / 上色 / 高光或色盘），缺一维就会漂；
再加一句时代或工艺（`1990s OVA` / `shot on film and transferred` / `screen-printed`）会更稳。
可选值词槽见 `krea2-anime-prompt/references/krea2-anime-vocabulary.md` 第一节，按需各取一个：

| 维度 | 要写到的细节 | 写法示例（属性槽，不是要照抄的风格模板） |
| --- | --- | --- |
| 媒介 | 赛璐珞 / 厚涂 / 水彩 / 版画 / 数字插画 | `a cel animation still` |
| 线条 | 粗细、是否闭合、有没有断线 | `clean closed outlines with uniform weight` |
| 上色 / 阴影 | 平涂还是渐变、阴影边缘硬还是软 | `flat cel shading with hard shadow edges` |
| 高光 / 色盘 | 高光在哪儿、主色与强调色 | `glossy hair highlights against a muted teal palette` |

**组合步骤**：① 定一个主媒介 → ② 配一组线条 → ③ 定上色与阴影软硬 →
④ 给 2–4 个颜色和一个强调色 → ⑤ 需要时补时代 / 工艺。
五个槽各自只能选**一个**，选完就不要再往里塞第二个方向。

反面写法（必漂）：

```text
anime style, high quality, beautiful, masterpiece, best anime art
```

正面写法：

```text
A 1990s OVA cel animation still with clean closed outlines, flat cel shading and hard shadow
edges, glossy specular highlights on the hair, and a muted teal-and-rust palette held by one
saturated red accent.
```

## 二、把任何画风方向翻译成属性

用户说出的画风词（年代 / 媒介 / 画种 / 作者 / 作品）都不是可直接落笔的锚句，
先按下面五步拆，再写进正文；**拆完的句子里不再需要出现那个名字**：

1. **媒介**：手绘赛璐珞 / 数字平涂 / 水墨 / 网点印刷 / 厚涂；
2. **线条**：闭合还是开放、均匀还是抖动、有没有描边；
3. **上色**：平涂还是渐变、阴影是硬边还是柔化、有没有网点；
4. **色盘与高光**：主色、暗部色、一个强调色，高光是镜面还是哑光；
5. **时代与工艺**：年代感、纸张 / 胶片 / 印刷 / 扫描的痕迹。

任意一步拆不出来，就写「媒介 + 线条 + 上色 + 色盘 + 时代」五项兜底——
仍然比挂一个名字可靠。**不要在本 skill 里寻找「某某画风指纹表」**：本 skill 刻意不提供
任何按名字分类的指纹表，因为那类表格会把风格描述锁死到具体工作室。

## 三、防漂移：四道锁

1. **一句锚句**：画风只在开头出现一次；正文中间不再重复「anime style」这类词，
   也不再补第二个画派名。
2. **工艺词**：给一个工艺锚点（`cel animation` / `gouache` / `screen-toned`），
   它比形容词更难被模型忽略。
3. **色盘数字化**：给 2–4 个颜色，其中一个做强调色——色盘一固定，画风就很难跑。
4. **收束句**：结尾一句排除性描述（`the whole frame keeps one cel-shaded look`），
   抵消模型中途换风格。

二次出图风格不一致时，按这个顺序排查：锚句是否只有一个 → 工艺词是否给了 →
色盘是否固定 → 收束句是否在 → 正文是否混进了画派 / 工作室名字。

## 四、混合画风的正确姿势

用户要「赛璐珞 × 某个反差方向」时，用**一个主锚 + 一个有界限的偏移**：

```text
主锚：一个媒介 / 一种视觉方向（用属性写）
偏移：只偏移一到两层，并写明是哪层（通常是色盘或光，不是媒介）
```

写法示例（结构可抄，内容不可抄；全部是属性，不含任何工作室名）：

```text
The base is 1990s OVA cel animation — clean closed outlines and flat cel shading — but the
palette is pushed into neon magenta and cyan and the lighting is wet-street reflective,
which is the only cyberpunk element in the frame.
```

**禁止**：把三个媒介 / 三个画派并挂（必然互相稀释）；
也禁止用「某工作室 × 某工作室」的方式表述混合。

## 五、整场从句速查（社区实测最有效的一条）

社区实测（`krea2-wildcards` 整理的八条整场从句）证明：**让媒介描述整张画面**，
比「点名一种画风」强得多。对比：

| 写法 | 例 | 结果 |
| --- | --- | --- |
| 命名式（弱） | `a chibi scene` | 像画面里摆了个 Q 版玩偶 |
| 整场式（强） | `the whole scene drawn chibi: super-deformed proportions, huge head, tiny body, flat cel colour` | 整张按 Q 版重画 |

可直接改词使用的整场从句（约 100 字符，纯英文，纯属性，无名字）：

```text
The whole scene drawn as black-and-white manga: ink linework, screentone shading, no colour anywhere.
The whole scene as a watercolour storybook illustration: soft washes, gentle linework, painted background.
The whole scene as comic-book art: bold ink outlines, flat colour, halftone dots, drawn background.
The whole scene as a 1970s cel anime frame: hand-painted cels, muted palette, film grain, painted background.
The whole scene as a 1960s limited-animation cartoon: angular flat shapes, off-register colour, painted backdrop.
```

从摄影切到插画时的三条替换（社区总结）：`facing the camera` → `facing the viewer`；
`shallow depth of field` → `simplified background detail`；
镜头与影棚光术语 → 笔触 / 色盘 / 纸张 / 油墨 / 印刷术语。

## 六、用了 LoRA 时怎么写

Krea 2 的官方风格 LoRA 用**触发词**驱动，例：`Purple retro anime style`。规则：

1. **触发词逐字照抄**，不要翻译、不要拆开、不要塞进句子中间；
2. **摆位按模型卡走**：官方风格 LoRA（如 `Krea-2-LoRA-retroanime`）放**末尾**；
   部分社区 LoRA（如 `@snkbrush`）要求放**开头**，后面用平实句子描述；
   模型卡没写时**先用末尾**（官方风格 LoRA 的默认）；
3. **正文描述必须与触发词指向同一画风**——触发词说 retro，正文却写 modern digital
   painting，两者会互相拉扯；
4. **不写 LoRA 权重**（`0.8` 这类数值属于工作流，不进提示词）；
5. 没有 LoRA 时**不要**自己编触发词——那些词没有对应权重，写了只有噪声。

```text
<主体与场景的自然语言描述> … , Purple retro anime style
```

## 七、常见失败与修法

| 症状 | 根因 | 修法 |
| --- | --- | --- |
| 两次出图风格不一样 | 锚句太长 / 分散 / 没有工艺词 | 压成一句、补工艺词、加收束句 |
| 像「通用 AI 插画」 | 只有 `anime style` 这类空词 | 换四维锚句，点名一个明确的视觉方向 |
| 多个画风混成四不像 | 多锚并挂 / 写了几个工作室名 | 只留一个主锚，偏移只动一到两层 |
| 风格被拽偏到某个具体流派 | 正文里出现了工作室 / 画师 / 作品名当风格锚 | 删掉名字，改写成媒介 / 线条 / 上色 / 色盘 / 时代 |
| 脸崩 / 线条糊 | 线条维度没写 | 补 `clean closed outlines` / 线宽一致性 |
| 上了 LoRA 但没效果 | 触发词被改写或位置太靠前 | 原样照抄、放到末尾 |
| 上了 LoRA 反而怪 | 正文画风与触发词冲突 | 让正文描述与触发词同向 |
| 画内文字乱码 / 漏字 | 没给确切文本，或用了中文引号 | 用英文双引号逐字写出确切文本，1–3 词 |
| 上色发灰 | 阴影边缘没定软硬 | 明写 `hard shadow edges` 或 `soft airbrushed transitions` |

## 八、自检清单

- [ ] 全篇只有**一句**画风锚句，且四维齐全（媒介 / 线条 / 上色 / 高光或色盘）；
- [ ] 有一个工艺锚点（cel / gouache / screen-tone / film）；
- [ ] 色盘 2–4 色且有一个强调色；
- [ ] 收束句确认整张保持同一画风；
- [ ] 混合画风时只有一个主锚 + 明确写在哪一层偏移；
- [ ] **正文里没有工作室 / 导演 / 画师 / 作品名当风格锚**（用户点名时已翻译成属性）；
- [ ] 画内文字用英文双引号逐字写出确切文本，或用排除句明确无文字；
- [ ] LoRA 触发词原样、放末尾、与正文同向（无 LoRA 则完全不提触发词）；
- [ ] 没有 `masterpiece` / `score_9` / `8k` / 权重语法 / 参数数值；
- [ ] 没有标题行、代码块围栏、解释与结尾建议。

## 示例

**输入**：「Krea 2 画一张放学后教室，一个女生靠在窗边，桌上有个写着 TEA 的罐子，画风干净、轻阴影、发丝分明」

```text
A clean cel-shaded anime illustration: closed linework with uniform weight, very light
shading that only deepens at contact points, hair grouped into clearly separated strands with
neat specular highlights in the eyes, and a soft warm palette of cream walls, pale wood and one
cobalt sky seen through the window. A girl in a navy sailor uniform leans against the window
frame with one elbow on the sill, her sleeve creasing where it folds against the metal; late
afternoon light comes through the glass from behind her and lays a long soft rectangle across
the floor and the desk beside her, where a half-open notebook and a cold can of tea with a small
printed label reading "TEA" sit. The classroom behind holds rows of desks receding in clean
perspective, chalk dust drifting in the light. The whole frame keeps one flat, evenly lit cel
look with no painterly texture.
```

## 参考

社区整场从句、触发词摆位实测、CFG / Clip Skip 避坑、跨格 character_id 做法，
见 `references/krea2-anime-community-notes.md`。

## 边界

- 不执行脚本、不生成图片、不调 API。
- 不写 LoRA 权重、步数、CFG、分辨率（由工作流决定）。
- 不提供任何按工作室 / 画师 / 作品分类的画风指纹表；风格只用视觉属性描述。
- 不复制任何具体作品的画面构图，只描述可观察的视觉指纹。
- 画风描述只作视觉取向，不代表任何授权或关联；模仿具体作品需自行处理版权。
