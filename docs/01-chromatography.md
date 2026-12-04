# 色谱与质谱 · 检测设备与接口

> 化工/制药厂内实验室常用色谱与质谱检测设备 6 种。含典型型号、可检测指标、通讯接口与协议、输出文件格式、LIMS 对接建议。

## 这一类的对接特点

色谱质谱类仪器由厂商 CDS（色谱数据系统）独占控制，协议不公开。现实路径是 **CDS 定时导出 CDF/CSV/XML → 解析入库**，原始数据目录整体归档，不做实时读取。

## 设备索引

| 编号 | 设备 | 典型型号 | 接口 |
| --- | --- | --- | --- |
| 01 | 气相色谱仪 GC | Agilent 8890/8860、岛津 GC-2030、福立/磐诺 | LAN / RS-232 / USB |
| 02 | 气相色谱-质谱联用 GC-MS | Agilent 8890+5977、岛津 GCMS-QP2020 NX | LAN |
| 03 | 高效液相色谱 HPLC | Agilent 1260、Waters Arc/e2695、岛津 LC-20/40 | LAN |
| 04 | 超高效液相色谱 UHPLC/UPLC | Waters ACQUITY、Agilent 1290 | LAN |
| 05 | 离子色谱 IC | Metrohm 930/940、Thermo Dionex ICS-6000 | USB / LAN |
| 06 | 凝胶渗透色谱 GPC | Waters、Malvern OMNISEC、岛津 | LAN |

## 逐台明细

### CHROM-01 气相色谱仪 GC

| 项 | 内容 |
| --- | --- |
| 典型型号 | Agilent 8890/8860、岛津 GC-2030、福立/磐诺 |
| 可检测指标 | 溶剂纯度、有机杂质、残留溶剂、VOCs、永久性气体与烃类组成 |
| 典型场景 | 原料进厂纯度、IPC 中控、成品放行、环保 VOCs |
| 通讯接口 | LAN / RS-232 / USB |
| 通讯协议 | 厂商私有协议（CDS 工作站控制）；数据交换用 AIA/ANDI(netCDF)、AnIML |
| 输出格式 | .D（Agilent 数据目录）、.gcd（岛津 GCsolution）、.cdf、.csv、.pdf |
| 对接建议 | 经 CDS（OpenLab/LabSolutions）定时导出 CDF/CSV 到共享目录，LIMS 解析入库 |

### CHROM-02 气相色谱-质谱联用 GC-MS

| 项 | 内容 |
| --- | --- |
| 典型型号 | Agilent 8890+5977、岛津 GCMS-QP2020 NX |
| 可检测指标 | 未知物定性、痕量有机杂质、谱库检索（NIST 库） |
| 典型场景 | 未知物剖析、杂质溯源、研发剖析 |
| 通讯接口 | LAN |
| 通讯协议 | 厂商私有协议；交换用 ANDI-MS / mzML |
| 输出格式 | .D、.qgd（岛津 GCMSsolution）、.cdf、.mzML、.csv |
| 对接建议 | 结果表 CSV 解析入库，原始数据目录整体归档 |

### CHROM-03 高效液相色谱 HPLC

| 项 | 内容 |
| --- | --- |
| 典型型号 | Agilent 1260、Waters Arc/e2695、岛津 LC-20/40 |
| 可检测指标 | 主含量、有关物质、异构体比例、添加剂含量 |
| 典型场景 | 医药中间体/原药含量与有关物质放行 |
| 通讯接口 | LAN |
| 通讯协议 | 厂商私有协议（CDS） |
| 输出格式 | .D、.lcd（岛津 LCsolution）、Empower 工程/.raw、.cdf、.csv |
| 对接建议 | 经 CDS 导出对接；Empower 可走中间库视图 |

### CHROM-04 超高效液相色谱 UHPLC/UPLC

| 项 | 内容 |
| --- | --- |
| 典型型号 | Waters ACQUITY、Agilent 1290 |
| 可检测指标 | 同 HPLC，高通量快速分离 |
| 典型场景 | 高通量放行、研发方法开发 |
| 通讯接口 | LAN |
| 通讯协议 | 厂商私有协议（Empower/OpenLab） |
| 输出格式 | .raw、.D、.csv |
| 对接建议 | 同 HPLC |

### CHROM-05 离子色谱 IC

| 项 | 内容 |
| --- | --- |
| 典型型号 | Metrohm 930/940、Thermo Dionex ICS-6000 |
| 可检测指标 | 阴离子 F⁻/Cl⁻/NO₃⁻/SO₄²⁻/PO₄³⁻、阳离子 Na⁺/K⁺/Ca²⁺/Mg²⁺、铵根 |
| 典型场景 | 环保水样、电子化学品离子杂质、工艺水 |
| 通讯接口 | USB / LAN |
| 通讯协议 | 厂商私有协议（Chromeleon / MagIC Net） |
| 输出格式 | 私有工程文件 + .csv/.pdf 导出 |
| 对接建议 | CSV 导出解析入库 |

### CHROM-06 凝胶渗透色谱 GPC

| 项 | 内容 |
| --- | --- |
| 典型型号 | Waters、Malvern OMNISEC、岛津 |
| 可检测指标 | 分子量 Mw/Mn/Mz、分子量分布 PDI |
| 典型场景 | 聚合物/树脂/新材料分子量控制 |
| 通讯接口 | LAN |
| 通讯协议 | 厂商私有协议 |
| 输出格式 | .csv、.pdf 报告 |
| 对接建议 | 报告解析入库 |

---

编号规则：`CHROM-NN` 为全仓库唯一标识，NN 在本分类内从 01 递增。跨页引用设备时请带上前缀（如 `CHROM-03`），不要只写「03 号设备」。
