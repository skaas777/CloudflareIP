全自动优选CF的IP，包含美国US，日本JP，新加坡SG，德国DE，荷兰NL等cloudflare每天每小时自动优选IP，自动生成CF免费Vless节点。

<b>手搓CF节点极简版</b>：<a href=https://github.com/gslege/CloudflareIP/blob/main/CF-Worker/_worker.js>_worker.js</a>，推荐使用Pages部署，无需自定义域名而且稳定，默认UUID：04c808e2-0b59-47b0-a54b-32fc7ef1c902 建议部署时修改，然后用<b><a href=https://ip.cloudip.ggff.net>手搓CF节点生成器</a></b>生成节点导入到v2ray或karing中使用。

复刻本仓库然后部署到cloudflare上，即可生成自己的节点生成器页面！

<b>手搓CF节点生成器：https://ip.cloudip.ggff.net</b>

<b>免费Vless节点a</b>：https://free.cndyw.ggff.net/sub

<b>免费Vless节点b</b>：https://misaka.cndyw.ggff.net/sub

<b>免费自适应节点c：https://suba.cndyw.ggff.net/suba?sub</b>

<b>免费自适应节点d：https://subb.cndyw.ggff.net/subb?sub</b>

<b>免费Vless节点e</b>：https://raw.githubusercontent.com/gslege/CloudflareIP/refs/heads/main/Vless.txt

公益节点用的人多，会消耗完每天的流量额度，建议使用<a href=https://github.com/gslege/CloudflareIP/blob/main/CF-Worker/_worker.js>_worker.js</a>自己部署！

## 自动更新（GitHub Actions）

只有一个工作流 `.github/workflows/update-ip-lists.yml`：按固定顺序依次运行 `py/` 下的生成脚本，全部成功后才提交一次生成结果，任何脚本失败都会让运行失败。

- 每天 03:17（北京时间）定时运行一次，作为最低频率的兜底与失败重试。
- 也可在 Actions 页面手动运行，可只选部分脚本；手动运行默认只验证、不提交。
- 页面与节点订阅使用：`Me.txt` `SG.txt` `JP.txt` `US.txt` `DE.txt` `NL.txt` `Cdtools.txt` `Cfxyz.txt`（另有手工维护的 `country.txt` `More.txt`）；`All.txt` `Domain.txt` `Vless.txt` 作为 raw 下载入口保留。
