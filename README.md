# Atlas 网络地址库

[**打开 Atlas**](https://clearcdq.github.io/atlas/) · [站长工具](https://clearcdq.github.io/atlas/#/webmaster) · [IP 与 ASN](https://clearcdq.github.io/atlas/#/ip) · [域名解析](https://clearcdq.github.io/atlas/#/dns) · [网络诊断](https://clearcdq.github.io/atlas/#/diagnostics) · [批量查询](https://clearcdq.github.io/atlas/#/batch) · [数据质量](https://clearcdq.github.io/atlas/#/quality)

Atlas 是一个中文双栈地址查询与下载工具。静态网站运行在 GitHub Pages，浏览器按需读取带 SHA-256 摘要的分片。地理数据为估算，网络名称、登记信息、路由起源和 ISP 品牌的含义不同。两家来源不一致时分别显示。

## 从一个问题开始

| 我想了解 | 可以这样操作 |
| --- | --- |
| 地址或 AS 号对应哪个网络 | 在 [IP 与 ASN 查询](https://clearcdq.github.io/atlas/#/ip)输入 IPv4、IPv6 或 AS 号。单个 AS 号可预览和下载前缀。公网 IP 可主动点选 IPLocate 实时对照。 |
| 如何处理文本或开发数据 | [站长工具](https://clearcdq.github.io/atlas/#/webmaster)按九类展示 97 个工具入口，支持多关键词或原编号检索、星标收藏、示例和结果下载。可以从 [JSON 校验](https://clearcdq.github.io/atlas/#/webmaster/json)、[CSV 转换](https://clearcdq.github.io/atlas/#/webmaster/csv)、[IP 转换](https://clearcdq.github.io/atlas/#/webmaster/convert)和[地址段聚合](https://clearcdq.github.io/atlas/#/webmaster/ranges)开始。 |
| 一个域名解析到了哪里 | 在[域名解析](https://clearcdq.github.io/atlas/#/dns)输入 example.com，可选 Google、Cloudflare、阿里公共 DNS（实验性）、Quad9 无威胁拦截版、Control D 无过滤版。双栈最多同时对照三家。查看各地址地理估算、TTL 和别名。记录面板支持 A、AAAA、CNAME、MX、NS、SOA、TXT、CAA、PTR，可粘贴 JSON 或逐次同意后使用前三家在线查询。 |
| 如何查看各地连接质量 | 在[网络诊断](https://clearcdq.github.io/atlas/#/diagnostics)查看 Ping、TCPing 和 HTTP 记录，按地址族、节点或地区筛选，查看趋势、地图和导出。演示数据为合成样本。「在线实测」只检查 Atlas。点击开始后，Ping 和 TCPing 443 使用 [Globalping](https://globalping.io/terms) 匿名额度，参数和结果公开，服务可见请求 IP。HTTP 由浏览器直接读取正式首页。其他业务使用授权 JSON 导入。 |
| 一组地址哪些有冲突 | [批量 IP 查询](https://clearcdq.github.io/atlas/#/batch)支持粘贴或导入 TXT、CSV，最多 1,000 行、5 MiB。先预估分片流量，再执行。可查看失败、重复、冲突，导出 CSV 或 JSON。 |
| 怎样精确比较网段 | 使用[子网计算器](https://clearcdq.github.io/atlas/#/tools)或[地址集合运算](https://clearcdq.github.io/atlas/#/sets)。支持合并、求交、排除及自定义配方。国家与 ASN 来源工具分开计算，并核对配方与版本。 |
| 怎样下载某地的网段 | 在[国家与地区](https://clearcdq.github.io/atlas/#/world)查代码、中文和原名，或在[中国省市](https://clearcdq.github.io/atlas/#/china)按省份、城市和原文筛选。普通下载为 ZIP，包含地址文件、完整 NOTICE 和来源说明，可选择包内 gzip 压缩。 |
| 如何查云厂商或运营商 | [云与网络服务](https://clearcdq.github.io/atlas/#/cloud)和[运营商与教育网](https://clearcdq.github.io/atlas/#/isp)列出 Atlas 选取的 ASN。点选单号下载。目录只作导航，未认证经营关系，不提供整组导出。 |
| 如何核对官方服务清单 | [官方服务清单](https://clearcdq.github.io/atlas/#/cloud/official)提供八个入口，支持指定来源直读或本机导入。AWS、Atlassian 支持用户自备两版文件对照。清单导出未开放。 |
| 怎么看更新与纠错 | [数据质量](https://clearcdq.github.io/atlas/#/quality)显示版本变化、覆盖和缺口。[来源与许可](https://clearcdq.github.io/atlas/#/sources)列出日期和摘要，可保存纠错草稿。地址变化汇总对照 2026-12-28 与 2027-01-01。历史明细导入支持 2026-12-25 至 2026-12-28 的独立窗口。 |

## 站长工具

在目录按 `/` 聚焦搜索框，输入关键词后回车打开第一项。点击星标可在当前浏览器收藏工具。页面只保存主动收藏的工具编号，输入和结果不写入收藏或网址。移动端从“更多分类”选择类别，长表格可以横向滑动。

“原站对照”列出 162 个历史入口的去向及功能差异。相似操作共享页面。地区 DNS 需要自备表格，Gzip、HTTP、死链和备案工具分析自带记录。WebSocket 工具处理日志，定时刷新只生成复查清单。在线 IP 与 DNS 查询使用 Atlas 原有入口。开源库及词典的许可见站长工具页底部。

## 数据和许可

此版使用 **2027-01-01 采集的地址快照**。上线日期与采集日期分别计算。本版同时更新五个地址数据库。收录 82,984 个可下载 ASN、248 个国家或地区下载组。21 个云与网络服务分组、13 个运营商与教育网分组是项目编排的导航，名称和商标归各权利人。没有服务完整覆盖或厂商背书承诺。

- [IP Geolocation by DB-IP](https://db-ip.com/) 的 City、Country、ASN Lite 为 2027-01 月版，适用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。DB-IP 说明部分数据来自 [GeoNames](https://www.geonames.org/)。中国省市中文提示供搜索和显示，下载保留原始地名。
- IP address data powered by [IPLocate.io](https://www.iplocate.io/) 的 Country 和 ASN 免费库为 2027-01-01 UTC 版本，适用 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)。
- 地址数据经过字段筛选、排序、区间转 CIDR、分组和压缩。组织索引按 AS 号并列两来源原文。本站改编地址数据按 CC BY-SA 4.0 分享。转发时保留来源、署名、修改说明及相同许可。中文表使用 Unicode CLDR 48 的 246 项名称和 4 项项目用语，PS 保留原名，中文待核。详见[完整声明](site/NOTICE.txt)。
- 域名解析、实时服务和自带文件分别适用相应条款。站点不分发厂商官方清单、实时查询响应或用户导入资料。

## 网络请求与隐私

查询内容不写入网址。网站托管方可见请求 IP 和分片路径，可能推断部分查询范围。批量输入、配方及本机导入的报告在浏览器处理。导出文件可能包含原始输入，请妥善保管。

阿里匿名 JSON 接口仅用于低频辅助诊断，可能限流、拒答或停用，没有服务等级保证。请先阅读[免费服务声明](https://help.aliyun.com/zh/dns/free-service-disclaimer)。提交在线 DNS 查询后，所选解析器可见问题名、记录类型和请求 IP。请勿提交内部名称。只有主动查询 IPLocate 时才向其发送所选公网 IP，匿名额度按出口共享。DB-IP 使用快照。主动读取官方清单或打开外链会连接相应服务。

RDAP、PeeringDB 和 BGP 提供外部核验入口及兼容报告导入。情报只读取自备报告。本站没有常驻查询后端、托管批量作业或设备下发功能。

## 维护与回退

此仓库只存放独立静态交付物。上游版本检查与候选生成独立于网站，新增数据需要人工复核和部署。维护者可在仓库根目录执行以下命令，然后打开 [本地预览](http://127.0.0.1:8080/)。

~~~shell
python -I -B -X utf8 verify.py
python -m http.server 8080 --bind 127.0.0.1 --directory site
~~~

[Atlas Pages 工作流](.github/workflows/pages.yml)在默认分支手动启动。核对获准的 [inventory.json](inventory.json) SHA-256 和许可后，仅部署站点目录。需要回退时，通过新提交恢复[上一生产版](https://github.com/clearcdq/atlas/commit/2887742447dcee7b23feaf8112f6f80e307a2d9d)完整文件集，核对对应清单并重新部署。
