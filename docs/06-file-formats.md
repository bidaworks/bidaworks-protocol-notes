# 数据文件格式一览

> 实验室仪器常见 23 类数据文件格式：归属体系、开放性、典型来源、解析建议。

## 开放性是选型的第一个筛子

同一个指标，不同厂商导出的文件能不能读，取决于格式是否开放。下面这张表按开放性分三档：

- **开放**：有公开规范或公共库，任何语言都能解析（`.cdf`、`.jdx`、`.mzML`、`.animl`、`.csv`、`.json`）
- **半开放**：结构公开但无正式标准，靠社区库（`.spc`）
- **私有**：厂商自定义，只能靠该厂商软件导出（`.D`、`.raw`、`.spa`、`.gcd/.lcd/.qgd`、`.wiff`）

私有格式的对策不是破解，而是**要求导出通用格式并归档原文件**——原文件是审计证据，导出件是解析数据，两者都要留。

## 格式总表

| # | 扩展名 | 说明 | 归属 | 开放性 | 典型来源 |
| --- | --- | --- | --- | --- | --- |
| 01 | `.cdf` | AIA/ANDI 色谱/质谱数据（netCDF 二进制） | ASTM E1947/E1948 | 开放（netCDF 公共库） | Agilent/岛津/Thermo 等 CDS 导出 |
| 02 | `.animl` | AnIML 分析信息标记语言（XML） | ASTM E13.15 | 开放 | 支持 AnIML 的仪器软件/数据系统 |
| 03 | `.jdx / .dx / .jcm` | JCAMP-DX 光谱/色谱数据交换（ASCII） | IUPAC | 开放（纯文本） | FTIR/UV/NMR 导出、NIST 谱库 |
| 04 | `.spc` | Galactic/Thermo 通用光谱格式 | 事实标准 | 半开放（结构公开） | OMNIC、多数光谱软件 |
| 05 | `.spa` | Thermo OMNIC FTIR 原生光谱 | Thermo 私有 | 私有 | Nicolet 系列红外 |
| 06 | `.sp` | PerkinElmer 光谱原生格式 | PE 私有 | 私有 | PE 红外/荧光 |
| 07 | `.0/.1/…（编号文件）` | Bruker OPUS 光谱数据文件 | Bruker 私有 | 私有 | Bruker FTIR |
| 08 | `.D（数据目录）` | Agilent ChemStation/OpenLab 数据目录（内含 .ch 信号、.ms、序列等） | Agilent 私有 | 私有 | Agilent GC/LC/GC-MS |
| 09 | `.gcd / .lcd / .qgd` | 岛津 GCsolution / LCsolution / GCMSsolution 数据文件 | 岛津私有 | 私有 | 岛津 GC/LC/GC-MS |
| 10 | `.raw` | Waters MassLynx/Empower、Thermo Xcalibur 原始数据 | 各厂商私有 | 私有 | Waters UPLC/MS、Thermo LC-MS |
| 11 | `.wiff` | SCIEX 质谱数据 | SCIEX 私有 | 私有（有公开查看器） | SCIEX LC-MS/MS |
| 12 | `.mzML / .mzXML` | 开放质谱数据交换格式（XML） | HUPO-PSI | 开放 | 各类质谱（经转换） |
| 13 | `.d（MassHunter）` | Agilent 质谱数据目录 | Agilent 私有 | 私有 | Agilent ICP-MS/GC-MS/LC-MS |
| 14 | `.cmbx 等` | Thermo Chromeleon 序列/数据工程 | Thermo 私有 | 私有 | Dionex IC、Thermo LC/GC |
| 15 | `.csv / .txt / .asc` | 通用 ASCII 表格/文本导出 | 通用 | 开放 | 几乎所有仪器软件 |
| 16 | `.pdf` | 检测报告文档 | ISO 32000 | 开放 | 各类仪器报告 |
| 17 | `.xlsx` | Excel 导出表 | ECMA-376 | 开放 | 仪器导出、人工台账 |
| 18 | `.xml` | 通用 XML（AnIML/LabX/部分 CDS 导出载体） | W3C | 开放 | Mettler LabX、现代仪器软件 |
| 19 | `.json` | REST API 数据载体 | 通用 | 开放 | 现代仪器云平台、IoT 网关 |
| 20 | `.h5 / .hdf5` | HDF5 层次数据容器（Allotrope ADF 的基础） | HDF Group | 开放（容器） | Allotrope 生态、科研数据 |
| 21 | `.nc` | netCDF 通用科学数据 | Unidata | 开放 | 科学数据/部分仪器 |
| 22 | `.mol / .sdf` | 化学结构文件 | 事实标准 | 开放 | 结构数据、谱库配套 |
| 23 | `NodeSet2.xml` | OPC UA 信息模型定义文件 | OPC Foundation | 开放 | OPC UA/LADS 设备建模 |

## 逐项解析建议

### 01 · `.cdf`

| 项 | 内容 |
| --- | --- |
| 格式 | AIA/ANDI 色谱/质谱数据（netCDF 二进制） |
| 归属体系 | ASTM E1947/E1948 |
| 开放性 | 开放（netCDF 公共库） |
| 典型来源 | Agilent/岛津/Thermo 等 CDS 导出 |
| 解析建议 | 色谱数据入库首选交换格式，用 netCDF 库解析 |

### 02 · `.animl`

| 项 | 内容 |
| --- | --- |
| 格式 | AnIML 分析信息标记语言（XML） |
| 归属体系 | ASTM E13.15 |
| 开放性 | 开放 |
| 典型来源 | 支持 AnIML 的仪器软件/数据系统 |
| 解析建议 | 按 XSD 校验后 XML 解析（本目录已附两个 XSD） |

### 03 · `.jdx / .dx / .jcm`

| 项 | 内容 |
| --- | --- |
| 格式 | JCAMP-DX 光谱/色谱数据交换（ASCII） |
| 归属体系 | IUPAC |
| 开放性 | 开放（纯文本） |
| 典型来源 | FTIR/UV/NMR 导出、NIST 谱库 |
| 解析建议 | 文本解析容易，FTIR 对接现实选择（本目录已附规范 PDF 与样例） |

### 04 · `.spc`

| 项 | 内容 |
| --- | --- |
| 格式 | Galactic/Thermo 通用光谱格式 |
| 归属体系 | 事实标准 |
| 开放性 | 半开放（结构公开） |
| 典型来源 | OMNIC、多数光谱软件 |
| 解析建议 | 有成熟开源解析库（如 Python spc 库） |

### 05 · `.spa`

| 项 | 内容 |
| --- | --- |
| 格式 | Thermo OMNIC FTIR 原生光谱 |
| 归属体系 | Thermo 私有 |
| 开放性 | 私有 |
| 典型来源 | Nicolet 系列红外 |
| 解析建议 | OMNIC 中另存 .jdx/.spc 后解析，原文件归档 |

### 06 · `.sp`

| 项 | 内容 |
| --- | --- |
| 格式 | PerkinElmer 光谱原生格式 |
| 归属体系 | PE 私有 |
| 开放性 | 私有 |
| 典型来源 | PE 红外/荧光 |
| 解析建议 | 同上，转通用格式后解析 |

### 07 · `.0/.1/…（编号文件）`

| 项 | 内容 |
| --- | --- |
| 格式 | Bruker OPUS 光谱数据文件 |
| 归属体系 | Bruker 私有 |
| 开放性 | 私有 |
| 典型来源 | Bruker FTIR |
| 解析建议 | OPUS 软件导出通用格式后解析 |

### 08 · `.D（数据目录）`

| 项 | 内容 |
| --- | --- |
| 格式 | Agilent ChemStation/OpenLab 数据目录（内含 .ch 信号、.ms、序列等） |
| 归属体系 | Agilent 私有 |
| 开放性 | 私有 |
| 典型来源 | Agilent GC/LC/GC-MS |
| 解析建议 | 不直接解析，经 CDS 导出 CDF/CSV；目录整体归档 |

### 09 · `.gcd / .lcd / .qgd`

| 项 | 内容 |
| --- | --- |
| 格式 | 岛津 GCsolution / LCsolution / GCMSsolution 数据文件 |
| 归属体系 | 岛津私有 |
| 开放性 | 私有 |
| 典型来源 | 岛津 GC/LC/GC-MS |
| 解析建议 | 经 LabSolutions 导出 CDF/CSV 后解析 |

### 10 · `.raw`

| 项 | 内容 |
| --- | --- |
| 格式 | Waters MassLynx/Empower、Thermo Xcalibur 原始数据 |
| 归属体系 | 各厂商私有 |
| 开放性 | 私有 |
| 典型来源 | Waters UPLC/MS、Thermo LC-MS |
| 解析建议 | 经 Empower/Chromeleon 导出；原始文件归档 |

### 11 · `.wiff`

| 项 | 内容 |
| --- | --- |
| 格式 | SCIEX 质谱数据 |
| 归属体系 | SCIEX 私有 |
| 开放性 | 私有（有公开查看器） |
| 典型来源 | SCIEX LC-MS/MS |
| 解析建议 | 导出 mzML 后解析 |

### 12 · `.mzML / .mzXML`

| 项 | 内容 |
| --- | --- |
| 格式 | 开放质谱数据交换格式（XML） |
| 归属体系 | HUPO-PSI |
| 开放性 | 开放 |
| 典型来源 | 各类质谱（经转换） |
| 解析建议 | 有成熟开源解析生态（OpenMS/pymzML） |

### 13 · `.d（MassHunter）`

| 项 | 内容 |
| --- | --- |
| 格式 | Agilent 质谱数据目录 |
| 归属体系 | Agilent 私有 |
| 开放性 | 私有 |
| 典型来源 | Agilent ICP-MS/GC-MS/LC-MS |
| 解析建议 | CSV 导出解析 + 目录归档 |

### 14 · `.cmbx 等`

| 项 | 内容 |
| --- | --- |
| 格式 | Thermo Chromeleon 序列/数据工程 |
| 归属体系 | Thermo 私有 |
| 开放性 | 私有 |
| 典型来源 | Dionex IC、Thermo LC/GC |
| 解析建议 | Chromeleon 导出 CSV/TXT 后解析 |

### 15 · `.csv / .txt / .asc`

| 项 | 内容 |
| --- | --- |
| 格式 | 通用 ASCII 表格/文本导出 |
| 归属体系 | 通用 |
| 开放性 | 开放 |
| 典型来源 | 几乎所有仪器软件 |
| 解析建议 | LIMS 最常用的对接载体，需防人工改数（建议直采优先） |

### 16 · `.pdf`

| 项 | 内容 |
| --- | --- |
| 格式 | 检测报告文档 |
| 归属体系 | ISO 32000 |
| 开放性 | 开放 |
| 典型来源 | 各类仪器报告 |
| 解析建议 | 仅作存档与在线查看，不作为解析数据源 |

### 17 · `.xlsx`

| 项 | 内容 |
| --- | --- |
| 格式 | Excel 导出表 |
| 归属体系 | ECMA-376 |
| 开放性 | 开放 |
| 典型来源 | 仪器导出、人工台账 |
| 解析建议 | 模板化后可解析入库 |

### 18 · `.xml`

| 项 | 内容 |
| --- | --- |
| 格式 | 通用 XML（AnIML/LabX/部分 CDS 导出载体） |
| 归属体系 | W3C |
| 开放性 | 开放 |
| 典型来源 | Mettler LabX、现代仪器软件 |
| 解析建议 | 按各自 Schema 解析 |

### 19 · `.json`

| 项 | 内容 |
| --- | --- |
| 格式 | REST API 数据载体 |
| 归属体系 | 通用 |
| 开放性 | 开放 |
| 典型来源 | 现代仪器云平台、IoT 网关 |
| 解析建议 | API 对接首选 |

### 20 · `.h5 / .hdf5`

| 项 | 内容 |
| --- | --- |
| 格式 | HDF5 层次数据容器（Allotrope ADF 的基础） |
| 归属体系 | HDF Group |
| 开放性 | 开放（容器） |
| 典型来源 | Allotrope 生态、科研数据 |
| 解析建议 | 跟踪为主，现阶段解析成本高 |

### 21 · `.nc`

| 项 | 内容 |
| --- | --- |
| 格式 | netCDF 通用科学数据 |
| 归属体系 | Unidata |
| 开放性 | 开放 |
| 典型来源 | 科学数据/部分仪器 |
| 解析建议 | netCDF 库解析 |

### 22 · `.mol / .sdf`

| 项 | 内容 |
| --- | --- |
| 格式 | 化学结构文件 |
| 归属体系 | 事实标准 |
| 开放性 | 开放 |
| 典型来源 | 结构数据、谱库配套 |
| 解析建议 | 谱库检索场景使用 |

### 23 · `NodeSet2.xml`

| 项 | 内容 |
| --- | --- |
| 格式 | OPC UA 信息模型定义文件 |
| 归属体系 | OPC Foundation |
| 开放性 | 开放 |
| 典型来源 | OPC UA/LADS 设备建模 |
| 解析建议 | 设备信息模型设计参考（本目录已附 LADS 版本） |
