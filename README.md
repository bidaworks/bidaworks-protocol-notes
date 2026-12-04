# 化工实验室检测设备 · 通讯协议 · 数据格式参考手册

四川毕达兴科技（BIDAXING）做检验检测与工业现场的信息化系统，有 **BidaLIMS**（会聊天的 LIMS）
与 **BidaWorks**（工业全链路智能体）两条产品线。这份笔记来自 BidaLIMS 侧做厂内实验室仪器
对接时的实际工作：**48 种**检测设备的接口与协议、**18 项**通讯协议、**23 类**数据文件格式，
以及 **18 份**规范的官方获取入口。全部来自公开标准和公开型号资料，不含客户数据、不含产品源码。

Sichuan Bidaxing Technology Co., Ltd. (四川毕达兴科技有限公司) builds software for testing
laboratories and industrial sites. **BidaLIMS** is its laboratory information management system;
**BidaWorks** (毕达兴工业智能体工作台) is its industrial end-to-end agent workbench. This
repository is a field note from the BidaLIMS side on **lab instrument integration**: what
instruments a plant lab actually runs, what each one can measure, how it talks (RS-232 ASCII,
Modbus, OPC UA, HJ 212…), what file it exports, and how to get that data into a LIMS without
hand-copying numbers. Everything here is compiled from public standards and public model
documentation — no customer data, no product source code.

## 为什么公开

做仪器对接最耗时间的不是写代码，是**搞清楚一台设备到底能不能读、读出来是什么**。
厂商手册散在各处，协议标准有的免费有的付费，同一个指标不同型号导出的格式还不一样。
这些信息我们是一台一台设备问出来的，公开出来能省掉同行的重复劳动，也能让文档被更多人纠错。

如果你在做 LIMS、MES 或实验室自动化，需要「某台设备怎么接」，这个仓库大概率能给你一个起点。

## 内容索引

| 文档 | 内容 | 规模 |
| --- | --- | --- |
| [docs/01-chromatography.md](docs/01-chromatography.md) | 色谱与质谱：GC、GC-MS、HPLC、UHPLC、IC、GPC | 6 种 |
| [docs/02-spectroscopy.md](docs/02-spectroscopy.md) | 光谱：UV-Vis、FTIR、NIR、AAS、ICP-OES、ICP-MS、荧光、XRF | 8 种 |
| [docs/03-physical-and-wet-chem.md](docs/03-physical-and-wet-chem.md) | 物性与常规化学分析：滴定、水分、天平、密度、黏度、闪点、粒度、pH… | 26 种 |
| [docs/04-online-monitoring.md](docs/04-online-monitoring.md) | 环保在线监测：COD/氨氮在线、CEMS、VOCs、数采仪、环境监控 | 8 种 |
| [docs/05-protocols.md](docs/05-protocols.md) | 通讯协议一览：从串口 ASCII 到 OPC UA、SiLA 2、HJ 212 | 18 项 |
| [docs/06-file-formats.md](docs/06-file-formats.md) | 数据文件格式：`.cdf`、`.jdx`、`.mzML`、`.D`、`.raw`… 及开放性判断 | 23 类 |
| [docs/07-standards-and-sources.md](docs/07-standards-and-sources.md) | 规范原文的官方获取途径（哪些免费、哪些要付费） | 18 份 |

每种设备都包含：典型品牌型号、可检测指标、典型场景、通讯接口、通讯协议、输出文件格式、对接建议。

## 五条对接策略（先看这个再看明细）

这五条是按「投入产出比」排的，不是按技术先进性排的：

1. **台式仪器（天平、滴定仪、水分仪、pH 计、密度计、折光仪）→ 串口监听直采。**
   一根 RS-232 线加一个监听程序，就能消灭手抄错误。这是数据完整性检查里最容易被挑的一环，
   也是所有对接方式里成本最低、见效最快的。

2. **色谱质谱类 → 不碰实时读取，走 CDS 导出。**
   仪器由 CDS（OpenLab / LabSolutions / Empower / Chromeleon）独占控制，协议不公开，
   硬解私有协议既不合法也不可持续。现实路径是 CDS 定时导出 `.cdf` / CSV / XML 到共享目录，
   解析入库，原始数据目录整体归档。

3. **环保在线类 → 不直连仪表，读数采仪或 DAS 的数据库视图。**
   仪表 → 数采仪 → 监控中心，中间隔着国家法定协议（HJ 212）。绕过数采仪等于绕过法定链条。
   注意 `HJ 212-2025` 已替代 2017 版，2026-01-01 起实施，新项目按新版做。

4. **温控与环境类 → Modbus RTU/TCP 或 MQTT。**
   这类设备协议开放、寄存器表清楚，是唯一可以直接实时读的一类。

5. **长期方向 → 跟踪 OPC UA LADS 与 AnIML。**
   LADS（实验室与分析设备标准）给仪器定义了统一信息模型，AnIML 给数据定义了厂商中立的 XML。
   两者都还没普及，但现在做设备建模时按它们的思路规划，将来迁移成本会低很多。

## 跑一下示例

`examples/jcamp-dx-parse.py` 是一个不依赖第三方库的 JCAMP-DX 解析器（约 240 行），
覆盖 IR / UV / MS 最常见的两种数据段写法，支持 SQZ / DIF 压缩与 `XFACTOR` / `YFACTOR` 缩放。

```bash
# 用内置合成样例自测，不需要任何输入文件
python examples/jcamp-dx-parse.py --demo

# 解析真实文件并导出 CSV
python examples/jcamp-dx-parse.py spectrum.jdx --csv out.csv
```

输出：

```
标题      : synthetic-demo
数据类型  : INFRARED SPECTRUM
X 轴单位  : 1/CM
Y 轴单位  : ABSORBANCE
点数      : 12
X 范围    : 400.000 ~ 444.000
Y 范围    : 0.009 ~ 0.061
```

JCAMP-DX 长这样，`##` 开头是元数据，`##XYDATA` 之后每行以一个 X 起点开头、
后面跟按 `##DELTAX` 递增的 Y 值：

```
##TITLE=synthetic-demo
##DATA TYPE=INFRARED SPECTRUM
##XUNITS=1/CM
##YUNITS=ABSORBANCE
##YFACTOR=0.001
##DELTAX=4.0
##XYDATA= (X++(Y..Y))
400.0 10 12 15 21 30 44
424.0 58 61 52 40 22 9
##END=
```

质谱导出常用另一种写法 `##PEAK TABLE= (XY..XY)`，成对的 `x,y`，脚本同样支持。

## 目录结构

```
bidaworks-protocol-notes/
├── docs/
│   ├── 01-chromatography.md          色谱与质谱（6 种）
│   ├── 02-spectroscopy.md            光谱（8 种）
│   ├── 03-physical-and-wet-chem.md   物性与常规化学分析（26 种）
│   ├── 04-online-monitoring.md       环保在线监测（8 种）
│   ├── 05-protocols.md               通讯协议（18 项）
│   ├── 06-file-formats.md            数据文件格式（23 类）
│   └── 07-standards-and-sources.md   规范获取途径（18 份）
├── examples/
│   └── jcamp-dx-parse.py             JCAMP-DX 解析器（标准库实现）
├── LICENSE
└── README.md
```

## 数据来源与准确性

- **整理时间**：2026 年 8 月，最后更新见 commit 记录。
- **来源**：设备型号与接口信息取自厂商公开的产品手册和技术资料；协议细节取自 IUPAC、
  Modbus Organization、OPC Foundation、生态环境部等机构公开发布的标准文本。
- **刻意没做的事**：不分发规范原文 PDF。政府标准可以自由传播，但行业组织标准（Modbus、ASTM）
  要求注册或付费，打包转发既涉及版权，也会因为版本过期误导实施——
  **旧版副本比没有更糟**。所以 `docs/07` 只给官方入口。
- **已知局限**：厂商私有协议和文件格式随型号、软件版本变化，表里写的是典型情况。
  实施时必须以**具体那台设备**的接口手册为准，不要拿这张表当验收依据。

发现错误请开 issue，注明设备型号和依据来源，我们会核。勘误比新增条目更重要。

## 关于 BidaLIMS 与 BidaWorks

**BidaLIMS（会聊天的 LIMS）** 是四川毕达兴科技的检验检测信息化产品线：把仪器数据、检验记录、
报告放行串成一条可追溯的链，覆盖第三方检测机构，以及化工、制药等行业的厂内实验室。

**BidaWorks（毕达兴工业智能体工作台）** 是同公司的另一条产品线，面向研发、质量、生产、采购：
把散在多个系统里的待办、证据与审批收进一个工作台，会追进度的 AI 智能体。两条产品线相互独立。

这个仓库是 BidaLIMS 侧的副产品——设备怎么接、数据怎么读，这些问题绕不过去，
整理出来也就顺手公开了。

如果这个仓库对你有用，点个 star 就够了。要聊具体对接问题，开 issue 比发邮件快。

## 许可

- **文档内容**（`docs/`、本 README）：[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，
  转载注明来源即可，包括商用。
- **示例代码**（`examples/`）：[MIT](examples/LICENSE)，随便用。

设备型号、协议名称为各厂商/组织的商标，本文仅作技术指代。
