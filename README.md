# 中国电商数据 API 示例：淘宝、京东、1688、拼多多（China E-commerce API）

[中文](#中文) · [English](#english)

## 中文

4 个平台的公开数据，用 Python 或 curl 读。每个平台一个目录，能单独运行。只需一把 EveryInfra API Key，不用平台账号和 Cookie。

| 平台 | 示例里有什么 | 每千次 | 全部接口 |
|---|---|---|---|
| [淘宝和天猫](taobao/) | 按关键词搜淘宝和天猫商品，读商品详情、买家评价和「问大家」 | $4.50 到 $13.50 | [5](https://everyinfra.com/taobao-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=taobao_zh_table) |
| [京东](jd/) | 按关键词搜商品，读商品详情、当前价格和买家评价 | $2.44 到 $8.00 | [10](https://everyinfra.com/jd-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=jd_zh_table) |
| [1688](alibaba1688/) | 按关键词搜批发商品，读商品详情、阶梯价和买家评价 | $2.44 到 $5.56 | [4](https://everyinfra.com/alibaba1688-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=alibaba1688_zh_table) |
| [拼多多 (Pinduoduo)](pinduoduo/) | 按关键词搜商品、读详情/评价、百亿补贴资格校验、店铺信息与实时热搜（全部实时同步 sync） | $3.00 到 $30.00 | [15](https://everyinfra.com/en/pinduoduo-api?ref=d1-pdd-wf-b1) |

「全部接口」一列是这个平台在线上一共有多少个接口，这 4 个平台合计 34 个。

### 快速开始

```bash
git clone https://github.com/everyinfra/china-ecommerce-api.git
cd china-ecommerce-api/taobao
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py search 咖啡机
```

换平台就进另一个目录，命令写在那个目录的 README 里。API Key 在控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=zh_quickstart#quickstart>

### 接进 Claude、Cursor（MCP）

远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key；服务器由 EveryInfra 运行，不用装本地程序。

Claude Code：

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor 等读 `mcp.json` 的客户端（[examples/mcp.json](examples/mcp.json)）：

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Claude 网页版和桌面版的自定义连接器、ChatGPT 只能填网址：填 <https://api.everyinfra.com/mcp/all>，连接时登录 EveryInfra 并允许，不用填 Key。完整步骤见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=zh_mcp>

### 怎么收费

按调用次数计费，没有月费。支持在控制台设置单 Key 消费上限与 RPM 速率限制。个别接口查到「内容不存在」也算一次调用，写在那个平台的 README 里。价格见 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=zh_pricing>

用数据时请遵守所在地法律和平台条款，用到昵称、头像等个人信息时只留业务用得上的字段。

## English

Read public data from 4 platforms with Python or curl. Each platform has its own folder that runs on its own. You need one EveryInfra API key and no platform account or cookie.

| Platform | What the example reads | Per 1,000 calls | All endpoints |
|---|---|---|---|
| [Taobao](taobao/) | Search Taobao and Tmall products by keyword and read product details, buyer reviews, and buyer questions | $4.50 to $13.50 | [5](https://everyinfra.com/en/taobao-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=taobao_en_table) |
| [JD.com](jd/) | Search products by keyword and read product details, the current price, and buyer reviews | $2.44 to $8.00 | [10](https://everyinfra.com/en/jd-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=jd_en_table) |
| [1688](alibaba1688/) | Search wholesale products by keyword and read a product's details, tiered prices, and buyer reviews | $2.44 to $5.56 | [4](https://everyinfra.com/en/alibaba1688-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=alibaba1688_en_table) |
| [Pinduoduo](pinduoduo/) | Search Pinduoduo products, read SKU details & buyer reviews, check 10B Subsidy eligibility, shop info & trending searches (15 sync endpoints) | $3.00 to $30.00 | [15](https://everyinfra.com/en/pinduoduo-api?ref=d1-pdd-wf-b1) |

The last column is the number of live endpoints for that platform, 34 in total.

### Quick start

```bash
git clone https://github.com/everyinfra/china-ecommerce-api.git
cd china-ecommerce-api/taobao
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py search 咖啡机
```

For another platform, go to its folder. The commands are in that folder's README. Create the API key in the console: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=en_quickstart#quickstart>

### Claude and Cursor (MCP)

The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. EveryInfra runs the server, so you install no local program.

Claude Code:

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor and other clients that read `mcp.json` ([examples/mcp.json](examples/mcp.json)):

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Custom connectors in Claude on the web and desktop, and ChatGPT, accept only a URL. Enter <https://api.everyinfra.com/mcp/all>, sign in to EveryInfra when asked, and allow access. You do not need to enter a key. Full steps: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=en_mcp>

### Price

Billing is per call, with no monthly fee. Set per-key USD spend caps and RPM limits in the console. A few endpoints count "this item does not exist" as one call, and the platform's README says so. Prices: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=en_pricing>

Follow applicable law and each platform's terms when you use the data. When you use personal information such as nicknames and avatars, keep only the fields you need.

<!-- ecosystem-shelf -->
## Official EveryInfra Ecosystem (138 Platforms · 1,142 Structured APIs)

- **Cloud CLI** (no local Chrome/cookies): [`everyinfra/everyinfra-cli`](https://github.com/everyinfra/everyinfra-cli) (`npx @everyinfra/cli` · `uvx --from everyinfra-cli everyinfra`)
- **Dify Marketplace Official Plugin**: [EveryInfra on Dify Marketplace](https://marketplace.dify.ai/plugins/everyinfra/everyinfra)
- **n8n Verified Community Node**: [`n8n-nodes-everyinfra@0.2.3`](https://github.com/everyinfra/n8n-nodes-everyinfra)
- **Official Chrome Extension**: [EveryInfra on Chrome Web Store](https://chromewebstore.google.com/detail/gnmkblkcbedikacekhcbjklafgdifknk)
- **MCP Server & SDKs** (Node · Python · Go · Ruby · LangChain · CrewAI · LlamaIndex · Haystack · PydanticAI · OpenAI Agents · Vercel AI): [`everyinfra/everyinfra-agent-plugins`](https://github.com/everyinfra/everyinfra-agent-plugins)
- **Full API Docs & Console**: [everyinfra.com/en/docs](https://everyinfra.com/en/docs?ref=d1-repo-cnecom-b1)
<!-- /ecosystem-shelf -->

## Updates

One data API test like the ones above, every day on Telegram: [t.me/everyinfra](https://t.me/everyinfra)

每天一条数据接口实测，发在 Telegram 频道：[t.me/everyinfra](https://t.me/everyinfra)

<!-- company-info -->
## Company

EveryInfra LLC · 30 N Gould St, Ste N, Sheridan, WY 82801, USA · +1 (307) 418-3419 · [everyinfra.com](https://everyinfra.com/en/pinduoduo-api?ref=d1-pdd-wf-b1)
<!-- /company-info -->

## License

MIT
