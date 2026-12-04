# 规范原文与官方获取途径

> 本文引用的 18 份规范/标准，按「可直接下载」与「需注册/付费/商务授权」分开列出，附官方入口。

## 一、可直接下载（12 份）

原文不在本仓库分发，只给官方入口；下表「文件」列为本文整理时的本地文件名，仅供对号入座。

| # | 文件 | 对应协议/格式 | 来源机构 | 地址 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 01 | HJ212-2017_污染物在线监控系统数据传输标准.pdf | HJ 212-2017（环保在线数据传输） | 生态环境部（官网） | [打开](https://www.mee.gov.cn/ywgz/fgbz/bz/bzwb/other/qt/201706/W020220223593176860729.pdf) | 官方全文 PDF（71 页）。注意：HJ 212-2025 已发布，2026-01-01 起实施并替代 2017 版，届时需更新 |
| 02 | Modbus_Application_Protocol_V1_1b3.pdf | Modbus 应用协议 V1.1b3 | Modbus Organization（经镜像站 ptzprotocols.com 获取，文档复制自 modbus.org 官方） | [打开](https://ptzprotocols.com/2%20Misc%20Protocols/Modbus/Modbus_Application_Protocol_V1_1b3.pdf) | modbus.org 官网现已改为注册后下载，直链失效，本次经镜像获取官方文档副本 |
| 03 | Modbus_over_serial_line_V1_02.pdf | Modbus 串行链路规范 V1.02 | 同上（镜像官方文档） | [打开](https://ptzprotocols.com/2%20Misc%20Protocols/Modbus/Modbus_over_serial_line_V1_02.pdf) | RTU/ASCII 帧格式与串口实现指南 |
| 04 | Modbus_Messaging_Implementation_Guide_V1_0b.pdf | Modbus TCP 实现指南 V1.0b | 同上（镜像官方文档） | [打开](https://ptzprotocols.com/2%20Misc%20Protocols/Modbus/Modbus_Messaging_Implementation_Guide_V1_0b.pdf) | TCP/IP 上的 Modbus 报文实现 |
| 05 | Modbus_TCP_Security_v36.pdf | Modbus/TCP 安全规范 v36 | 同上（镜像官方文档） | [打开](https://ptzprotocols.com/2%20Misc%20Protocols/Modbus/MB-TCP-Security-v36_2021-07-30.pdf) | TLS 加密与证书相关安全扩展 |
| 06 | JCAMP-DX_红外光谱交换协议_IUPAC.pdf | JCAMP-DX（光谱数据交换） | IUPAC 电子数据标准小组官网 jcamp-dx.org | [打开](http://www.jcamp-dx.org/protocols/dxir01.pdf) | 《JCAMP-DX 红外光谱计算机可读交换标准》全文 PDF |
| 07 | NIST样例_苯_红外光谱.jdx | JCAMP-DX 真实样例（红外） | NIST Chemistry WebBook（官网） | [打开](https://webbook.nist.gov/cgi/cbook.cgi?JCAMP=C71432&Index=0&Type=IR) | 苯（CAS 71-43-2）气相红外光谱，可用于解析程序联调 |
| 08 | NIST样例_苯_质谱.jdx | JCAMP-DX 真实样例（质谱） | NIST Chemistry WebBook（官网） | [打开](https://webbook.nist.gov/cgi/cbook.cgi?JCAMP=C71432&Index=0&Type=Mass) | 苯质谱数据，可用于解析程序联调 |
| 09 | AnIML_core_schema_v0.90.xsd | AnIML 核心 Schema | AnIML 官方 GitHub（ASTM E13.15 工作组） | [打开](https://raw.githubusercontent.com/AnIML/schemas/master/animl-core.xsd) | 当前版本 0.90（草案），正式 1.0 需跟踪 ASTM 发布 |
| 10 | AnIML_technique_schema_v0.90.xsd | AnIML 技术定义 Schema | 同上 | [打开](https://raw.githubusercontent.com/AnIML/schemas/master/animl-technique.xsd) | 技术定义文档（色谱/光谱等）的框架 Schema |
| 11 | OPC_UA_LADS.NodeSet2.xml | OPC UA LADS 信息模型 | OPC Foundation 官方 GitHub UA-Nodeset 仓库 | [打开](https://raw.githubusercontent.com/OPCFoundation/UA-Nodeset/master/LADS/Opc.Ua.LADS.NodeSet2.xml) | 实验室与分析设备标准（LADS）节点集，MIT 许可 |
| 12 | OPC_UA_LADS.Types.xsd | OPC UA LADS 数据类型 Schema | 同上 | [打开](https://raw.githubusercontent.com/OPCFoundation/UA-Nodeset/master/LADS/Opc.Ua.LADS.Types.xsd) | LADS 配套数据类型定义 |

## 二、需注册、付费或商务授权（6 份）

| # | 规范 | 来源机构 | 获取方式 | 说明 |
| --- | --- | --- | --- | --- |
| 01 | AIA/ANDI 色谱/质谱数据标准（ASTM E1947/E1948） | ASTM International | https://www.astm.org/e1947-98r18.html | 付费标准，需从 ASTM 官网购买；各 CDS 软件内嵌导出功能 |
| 02 | Allotrope Data Format（ADF）规范与本体 | Allotrope Foundation | https://www.allotrope.org | 会员制获取；ADF 基于 HDF5，制药 QC 数据归档方向 |
| 03 | OPC UA 核心规范（IEC 62541 系列） | OPC Foundation | https://reference.opcfoundation.org | 官网在线全文免费阅读（HTML），PDF 需会员；核心 NodeSet 亦在 UA-Nodeset 仓库 |
| 04 | MT-SICS 接口手册（Mettler 天平指令集） | Mettler Toledo | https://www.mt.com（支持/下载中心） | 随机文档或官网支持页免费下载，按天平型号选择 |
| 05 | SiLA 2 规范与示例 | SiLA Consortium | https://gitlab.com/SiLA2 | GitLab 开源仓库，含 XML Schema 与参考实现 |
| 06 | 各厂商 CDS 接口/SDK 文档（OpenLab、LabSolutions、Empower、Chromeleon） | 各仪器厂商 | 厂商商务渠道 | 需购买授权或签订接口协议后获取 |

## 三、本文为什么不分发原文

规范原文的版权归属各不相同：政府标准（如 HJ 212）可以自由传播，行业组织标准（如 Modbus、ASTM）则要求注册或付费获取。本文只给官方入口，不打包转发——一是版权，二是**旧版副本比没有更糟**：拿着过期版本去做环保联网或仪器对接，返工成本远高于重新下载一次。

需要原文时请从上面表格里的官方地址下载。`examples/` 里的示例脚本自带合成测试数据，不依赖任何第三方样例文件，克隆下来即可运行。
