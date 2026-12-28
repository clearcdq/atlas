# Atlas 网络地址库

[**打开 Atlas**](https://clearcdq.github.io/atlas/) · [域名解析](https://clearcdq.github.io/atlas/#/dns) · [云厂商与网络服务](https://clearcdq.github.io/atlas/#/cloud) · [来源与许可](https://clearcdq.github.io/atlas/#/sources)

Atlas 是一个中文双栈地址查询与下载工具。输入 IP 查看地理估算和网络组织，输入 AS 号下载关联前缀，也可以对照两个公共 DNS 解析器的结果。网站运行在 GitHub Pages 上，桌面和手机均可使用。

## 从一个问题开始

| 想查什么 | 试一试 |
| --- | --- |
| 这个 IP 属于哪个网络？ | 在 [IP 与 ASN 查询](https://clearcdq.github.io/atlas/#/ip)输入 `223.5.5.5` 或 `2400:3200::1`，对照两家给出的国家或地区、ASN 和匹配范围。点击 AS 号可继续查组织及前缀。 |
| 两个 DNS 返回的地址相同吗？ | 在[域名解析](https://clearcdq.github.io/atlas/#/dns)填入 `example.com`，选「两家对照」并点「解析」。查看 A、AAAA、TTL、答复中的 CNAME 和每个地址的地理估算。 |
| 想下载某个网络的地址段？ | 输入 `AS4134`，或从[运营商与教育网](https://clearcdq.github.io/atlas/#/isp)选择网络，预览 IPv4、IPv6 或双栈前缀。 |
| 想按云产品和区域筛选？ | 打开[官方服务清单](https://clearcdq.github.io/atlas/#/cloud/official)，选择 AWS 并读取清单，筛选 `EC2` 和 `ap-southeast-1` 后导出。 |
| 想找某地的网段？ | 在[国家与地区](https://clearcdq.github.io/atlas/#/world)搜中文、原名或两字母代码。在[中国省市](https://clearcdq.github.io/atlas/#/china)选广东，搜「深圳」。 |
| 这个 CIDR 包含哪些地址？ | 在[子网计算器](https://clearcdq.github.io/atlas/#/tools)输入 `192.0.2.17/24`，查看对齐后的网络、起止地址和数量，可判断 IP 是否在范围内或继续划分子网。 |

## 实时核对一个地址

查询公网 IP 或解析域名后，在对应的地址下点击「实时查询 IPLocate」。页面会显示本次在线响应的时间、地理估算、ASN 与可用的组织信息，并标注和同源快照的差异。每次只请求选中的一个地址。网络异常或额度不足时仍可使用双源快照和下载。

实时查询使用 [IPLocate 官方 API](https://www.iplocate.io/docs)，DB-IP 使用 Lite 快照。API 结果仅供本次对照，不并入下载内容。响应时间表示浏览器收到数据的时间，地理位置的更新频率由提供方决定。

## 下载时如何选择

- **按网络下载**　[云与服务网络](https://clearcdq.github.io/atlas/#/cloud)和运营商目录按列出的 ASN 汇总，合并完全相同的前缀，范围可能重叠。需要确认具体产品的地址时，请查厂商公布的清单。
- **按产品下载**　AWS、Atlassian、GitHub Meta 提供在线读取入口。Google Cloud、Google、Cloudflare、Cloudflare 中国、Fastly 通过官方 JSON 导入。遇到跨域限制、超时或 HTTP 403，可从相应官方链接下载 JSON 后在页面导入。单份文件上限为 8 MiB。
- **选格式**　站内快照支持 TXT、CSV、JSON，可选 gzip 压缩。TXT 每行一条 CIDR，适合程序读取。官方清单的 TXT 合并相同前缀，CSV 和 JSON 保留筛选后的服务记录。单独分享下载文件时请同时提供[署名及修改说明](site/NOTICE.txt)。

## 当前快照与数据口径

独立维护任务计划每天北京时间 14:23 检查 IPLocate 和 DB-IP 的上游版本。托管调度可能延迟。检测到变化时，程序下载五份原始数据、核对来源和校验值、检查双栈覆盖并生成候选包。通过人工复核后才会更新本站。当前生效日期见下方快照与站内「来源与许可」。

站内快照采集于 **2026-12-28**。收录 83,119 个可下载 ASN、21 组云与服务网络、13 组运营商与教育网、248 个国家或地区下载组。中文表覆盖 251 个代码，其中 BV、HM、ZZ 只出现在 DB-IP 数据中。

| 来源 | 数据版本 | 用途 |
| --- | --- | --- |
| [IP Geolocation by DB-IP](https://db-ip.com/) | City Lite、Country Lite、ASN Lite · 2026-12 | 中国大陆省市标签、国家或地区及 ASN 对照，按地址区间匹配。 |
| IP address data powered by [IPLocate.io](https://www.iplocate.io/) | Country、ASN · 2026-12-27 UTC | 按最长前缀查询国家或地区与 ASN，提供地区和网络分组下载。 |

页面保留来源冲突和未知项。地理位置是估算，省市标签可能细至街区。ASN 组织、地址登记、BGP 路由起源和接入品牌各有不同含义。请在用于生产网络策略前核对时效和实际范围。

DB-IP Lite 按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 提供，IPLocate 按 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 提供。本站对字段进行了筛选、区间转 CIDR、中文标注、分组及压缩，改编地址数据按 CC BY-SA 4.0 分享。再分发时请保留署名、原始链接、修改说明及相同许可。详见[来源文件与第三方声明](site/NOTICE.txt)。厂商在线服务和导入文件各自适用其条款。

## 哪些请求会离开浏览器

- 地址查询与下载按需读取同站数据分片并核对 SHA-256。查询值不写入站点网址。托管方可看到请求 IP 和分片路径，可能据此判断部分查询范围。子网计算在浏览器中完成。
- 点击「实时查询 IPLocate」或重新查询时，浏览器会将选中的公网 IP 发往 IPLocate。对方会看到出口 IP，请求可能跨境处理。同一出口共享[匿名配额](https://www.iplocate.io/docs/getting-started/quota-rate-limits)。站点不自动发起该查询，不转发域名，也不会把所查 IP 发给 DB-IP。
- 提交域名后，选定的 Google Public DNS 或 Cloudflare 会收到域名和请求 IP。两家结果来自同一客户端，可能受缓存和调度影响。页面不会访问目标网站。请勿向公共 DNS 提交内部域名。
- 读取官方清单或点击外部登记、路由核验链接时会访问相应服务。本地导入文件只在浏览器中处理。

## 预览和部署

本仓库保存可直接托管的静态站。`site/` 包含页面、[数据目录](site/catalog.json)、按需加载的压缩分片及署名文件。使用支持 Web Crypto、BigInt 和 DecompressionStream 的现代浏览器。仅本机预览和独立核验需要 Python 3.11 或更高版本。

在仓库根目录运行以下命令，核验成功后打开 [http://127.0.0.1:8080/](http://127.0.0.1:8080/)。按 Ctrl+C 停止。

~~~shell
python -I -B -X utf8 verify.py
python -m http.server 8080 --bind 127.0.0.1 --directory site
~~~

维护者可在 Settings → Pages 选择 GitHub Actions，并从 [Atlas Pages](https://github.com/clearcdq/atlas/actions/workflows/pages.yml) 手动发布已复核的默认分支版本。核对 [inventory.json](inventory.json) 的 SHA-256 和独立保存的发布记录，输入 64 位小写摘要并确认许可。[工作流](.github/workflows/pages.yml)验证文件、路径、来源和分片后只发布 `site/`。推送代码不会自动发布。

仓库中的 README、校验脚本、工作流及站内文件均列入清单。更新时需要同步生成并复核清单，保留上一版提交及其摘要。如需回退，通过新提交恢复已验证的完整版本，重新核验并手动发布。
