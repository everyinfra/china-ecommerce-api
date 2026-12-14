# 淘宝 API（Taobao API）

[中文](#中文) · [English](#english)

## 中文

本仓库用 Python 或 curl 读淘宝公开数据：按关键词搜淘宝和天猫商品，读商品详情、买家评价和「问大家」。只需一把 EveryInfra API Key，不用平台账号和 Cookie。这 4 个接口每千次 $4.50 到 $13.50，失败不收费。这个平台全部 5 个接口：<https://everyinfra.com/taobao-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=taobao_zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/china-ecommerce-api.git
cd china-ecommerce-api/taobao
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py search 咖啡机 --out items.csv
python main.py item "<商品链接>" --out item.json
python main.py reviews "<商品链接>" --out reviews.csv
python main.py questions "<商品链接>" --out questions.csv
```

- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=taobao_zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"taobao","action":"search","params":{"keyword":"咖啡机"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`product_detail`、`reviews`、`questions` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $13.50 |
| 商品详情 | `product_detail` | $4.50 |
| 评价 | `reviews` | $5.56 |
| 问题列表 | `questions` | $8.00 |

- 按调用次数计费，每次约 $0.0045 到 $0.0135。失败、参数错误和鉴权失败不收费，空结果除下面写明的以外也不收费。
- `product_detail`：商品不存在时也算一次调用。
- `reviews` 按要的条数计费，每 20 条算一次调用，没返回数据的部分不收费。

### 全部接口和价格

这个平台线上共 5 个接口，2026-12-14 的价格。上面示例没用到的，用同一个地址换 `action` 就能调。

| 接口 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $13.50 |
| 商品详情 | `product_detail` | $4.50 |
| 店铺资料 | `shop` | $5.56 |
| 评价 | `reviews` | $5.56 |
| 问题列表 | `questions` | $8.00 |

每个接口的参数和返回字段：<https://everyinfra.com/taobao-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=taobao_zh_all>

### 返回字段

下面是这 4 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `search`（关键词搜索）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `price` | 价格数值，不含货币符号；币种见 currency。 |
| `currency` | 价格币种代码（如 CNY、USD）。 |
| `price_basis` | price 是怎么来的（有价才给）。 |
| `shop_name` | 店铺名。 |
| `image_url` | 图片链接。 |
| `shop_id` | 店铺 ID（search 行与详情、店铺商品行里是同一个 ID）。 |
| `original_price` | 原价（划线价）；search 无折扣时与 price 相同。 |
| `discount_type` | 折扣/活动类型原文（如「特价秒杀」）。 |
| `category_id` | 类目 ID。 |
| `shop_score_description` | 店铺动态评分·描述相符（5 分制）。 |
| `search_rank` | 在本次搜索结果中的位置（search，从 1 起；翻页时接着往下数，第 3 页从 41 起）。 |
| `free_shipping` | 是否包邮。 |
| `selling_points` | 商品卖点标签列表。 |
| `images` | 图片链接列表：product_detail、search 是商品图（search 不含主图 image_url），reviews 是买家晒图（没晒图时没有这个字段）。 |
| `category_path` | 类目路径（面包屑，用「 > 」连接；product_detail 与 search 都可能有）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/taobao-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=taobao_zh_fields_search>

#### `product_detail`（商品详情）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `price` | 价格数值，不含货币符号；币种见 currency。 |
| `currency` | 价格币种代码（如 CNY、USD）。 |
| `price_basis` | price 是怎么来的（有价才给）。 |
| `stock` | 库存件数。 |
| `shop_name` | 店铺名。 |
| `skus` | 规格列表。 |
| `sku_count` | SKU 数量。 |
| `spec_values` | 返回了 spec_values 时，它是这件商品的全部规格值，id 为规格值标识、text 为规格文本；某个组合不在 skus 里，或在 skus 里库存为 0，就是当前买不了。 |
| `props_images` | 规格值配图，id 与 spec_values/props_ids 同一标识，image_url 为该规格的展示图。 |
| `main_image_url` | 主图（首图）。 |
| `description_images` | 详情页描述区长图列表（按页面出现顺序）。 |
| `description_html` | 详情页描述区原始 HTML（以图片标签为主）。 |
| `images` | 图片链接列表：product_detail、search 是商品图（search 不含主图 image_url），reviews 是买家晒图（没晒图时没有这个字段）。 |
| `has_price_range` | 是否区间价（多规格价格不同，product_detail）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/taobao-api/product_detail?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=taobao_zh_fields_product_detail>

#### `reviews`（评价）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `rating` | 评分。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `sku` | 规格。 |
| `buy_count` | 购买人数。 |
| `useful_count` | 评价被标有用次数。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_avatar_url` | 评价人头像链接（reviews）。 |
| `images` | 图片链接列表：product_detail、search 是商品图（search 不含主图 image_url），reviews 是买家晒图（没晒图时没有这个字段）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `next_page_token` | 翻页令牌：作为下一次请求的 page_token 原样传回取下一页（其余参数不变，24 小时内有效，只能用于同一个商品）；同一页每行的值相同，响应顶层也有同一个 next_page_token。 |
| `rating_scale` | 上一列 `rating` 的满分。 |
| `review_append` | 买家追评正文（有多条时按时间顺序换行拼接；没有追评时字段不出现）。 |

完整参数和字段：<https://everyinfra.com/taobao-api/reviews?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=taobao_zh_fields_reviews>

#### `questions`（问题列表）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `answer_count` | 「问大家」回答数。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `answers` | 问大家的回答内容。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/taobao-api/questions?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=taobao_zh_fields_questions>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 4 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py search 咖啡机 --out items.csv` | 2026-11-29 18:47 | 14 | $0.013500 |
| `python main.py item "<商品链接>" --out item.json` | 2026-11-29 18:47 | 1 | $0.004500 |
| `python main.py reviews "<商品链接>" --out reviews.csv` | 2026-11-29 18:48 | 20 | $0.005556 |
| `python main.py questions "<商品链接>" --out questions.csv` | 2026-11-29 18:48 | 10 | $0.008000 |

`product_detail` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "id": "732435348817",
  "title": "【礼物】格米莱3006A猫头鹰冷热双萃意式家用小型半自动咖啡机",
  "price": 3199.0,
  "currency": "CNY",
  "shop_name": "Gemilai格米莱官方旗舰店",
  "sku_count": 6
}
```

## English

This repo reads public Taobao data with Python or curl. You can search Taobao and Tmall products by keyword and read product details, buyer reviews, and buyer questions. You need one EveryInfra API key and no platform account or cookie. These 4 capabilities cost $4.50 to $13.50 per 1,000 calls, and failed calls are not charged. All 5 capabilities: <https://everyinfra.com/en/taobao-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=taobao_en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/china-ecommerce-api.git
cd china-ecommerce-api/taobao
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py search 咖啡机 --out items.csv
python main.py item "<item url>" --out item.json
python main.py reviews "<item url>" --out reviews.csv
python main.py questions "<item url>" --out questions.csv
```

- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=taobao_en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"taobao","action":"search","params":{"keyword":"咖啡机"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `product_detail`, `reviews`, and `questions` are in [examples/curl.sh](examples/curl.sh).

### Price

| `action` | Per 1,000 calls |
|---|---|
| `search` | $13.50 |
| `product_detail` | $4.50 |
| `reviews` | $5.56 |
| `questions` | $8.00 |

- Billing is per call, about $0.0045 to $0.0135 each. Failed calls, parameter errors and authentication failures are not charged, and neither are empty results except the ones listed below.
- `product_detail` also counts as one call when the item does not exist.
- `reviews` is billed by the rows you ask for: every 20 rows count as one call, and blocks that come back with no rows are not charged.

### All endpoints and prices

5 endpoints are live, with prices as of 2026-12-14. To call one that the example does not use, keep the same URL and change `action`.

| Endpoint | `action` | Per 1,000 calls |
|---|---|---|
| Search | `search` | $13.50 |
| Product details | `product_detail` | $4.50 |
| Shop | `shop` | $5.56 |
| Reviews | `reviews` | $5.56 |
| Questions | `questions` | $8.00 |

Parameters and fields for each endpoint: <https://everyinfra.com/en/taobao-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=taobao_en_all>

### Fields

These are the fields that the 4 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `search` (keyword search)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `price` | Price as a number without a currency symbol; see currency. |
| `currency` | Currency code of the price (for example CNY, USD). |
| `price_basis` | How price was obtained (present only when there is a price). |
| `shop_name` | Shop name. |
| `image_url` | Image link. |
| `shop_id` | Shop ID. |
| `original_price` | Original (struck-through) price. |
| `discount_type` | Discount or campaign type as written (for example flash sale). |
| `category_id` | Category ID. |
| `shop_score_description` | Shop rating for item-as-described, on a 5-point scale. |
| `search_rank` | Position in this search result (search), starting at 1; when paging it keeps counting, so page 3 starts at 41. |
| `free_shipping` | Whether shipping is free. |
| `selling_points` | Selling-point tags. |
| `images` | Image links: product photos on product_detail, the buyer's photos on reviews (absent when the review has none). |
| `category_path` | Category path (breadcrumb). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/taobao-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=taobao_en_fields_search>

#### `product_detail` (product details)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `price` | Price as a number without a currency symbol; see currency. |
| `currency` | Currency code of the price (for example CNY, USD). |
| `price_basis` | How price was obtained (present only when there is a price). |
| `stock` | Stock count. |
| `shop_name` | Shop name. |
| `skus` | List of variants (SKUs) of the listing. |
| `sku_count` | Number of SKUs. |
| `spec_values` | When spec_values is returned, it holds all variant values of the item; id identifies the value and text is its label. |
| `props_images` | Images for variant values: id matches spec_values and props_ids, and image_url is that variant's display image. |
| `main_image_url` | Main (first) image. |
| `description_images` | Long images in the description area, in page order. |
| `description_html` | Raw HTML of the description area, mostly image tags. |
| `images` | Image links: product photos on product_detail, the buyer's photos on reviews (absent when the review has none). |
| `has_price_range` | Whether the price is a range because variants cost different amounts (product_detail). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/taobao-api/product_detail?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=taobao_en_fields_product_detail>

#### `reviews` (reviews)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `rating` | Rating. **The scale varies by platform**: rating_scale on the same row gives the maximum (usually 5; Booking, Douban, iQIYI and NAVER use 10). |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `sku` | Variant the buyer purchased (reviews), such as color or size, as written on the review. |
| `buy_count` | How many times the reviewer bought the product, as shown on the review. |
| `useful_count` | How many times the review was marked useful. |
| `author_name` | Author's display name. |
| `author_avatar_url` | Reviewer avatar link (reviews). |
| `images` | Image links: product photos on product_detail, the buyer's photos on reviews (absent when the review has none). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `next_page_token` | Page token: pass it back unchanged as `page_token`, with the other parameters the same, to fetch the next page; valid for 24 hours and only for the same product. |
| `rating_scale` | Maximum of rating in the same row: 5 for five-star scales, 10 for ten-point scales. |
| `review_append` | Buyer's follow-up (appended) review text. |

All parameters and fields: <https://everyinfra.com/en/taobao-api/reviews?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=taobao_en_fields_reviews>

#### `questions` (questions)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `answer_count` | Number of answers to the buyer question. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `answers` | Answers to the buyer question. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/taobao-api/questions?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=taobao_en_fields_questions>

### Tested

Before release, we ran the 4 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py search 咖啡机 --out items.csv` | 2026-11-29 18:47 | 14 | $0.013500 |
| `python main.py item "<item url>" --out item.json` | 2026-11-29 18:47 | 1 | $0.004500 |
| `python main.py reviews "<item url>" --out reviews.csv` | 2026-11-29 18:48 | 20 | $0.005556 |
| `python main.py questions "<item url>" --out questions.csv` | 2026-11-29 18:48 | 10 | $0.008000 |
