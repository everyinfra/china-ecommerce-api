# 京东 API（JD.com API）

[中文](#中文) · [English](#english)

## 中文

本仓库用 Python 或 curl 读京东公开数据：按关键词搜商品，读商品详情、当前价格和买家评价。只需一把 EveryInfra API Key，不用平台账号和 Cookie。这 4 个接口每千次 $2.44 到 $8.00，失败不收费。这个平台全部 10 个接口：<https://everyinfra.com/jd-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=jd_zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/china-ecommerce-api.git
cd china-ecommerce-api/jd
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py search 咖啡机 --out items.csv
python main.py item <item_id> --out item.json
python main.py price <item_id>
python main.py reviews <item_id> --out reviews.csv
```

- `item`、`price`、`reviews` 的 `item_id` 用 `search` 结果里的 `item_id`（数字）。
- `search` 默认返回 5 条，`limit` 可设 1 到 30 条，每 5 条算一次调用；用 `next_page_token` 或 `page` 往后翻，最多到第 150 条。
- `price` 返回当前价格 `price` 和币种 `currency`。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=jd_zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"jd","action":"search","params":{"keyword":"咖啡机"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`product_detail`、`product_price`、`reviews` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $2.47 |
| 商品详情 | `product_detail` | $2.44 |
| 商品价格 | `product_price` | $5.56 |
| 评价 | `reviews` | $8.00 |

- 按调用次数计费，每次约 $0.0024 到 $0.0080。失败、参数错误和鉴权失败不收费，空结果也不收费。
- `search` 按要的条数计费，每 5 条算一次调用，没返回数据的部分不收费。

### 全部接口和价格

这个平台线上共 10 个接口，2026-12-14 的价格。上面示例没用到的，用同一个地址换 `action` 就能调。

| 接口 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $2.47 |
| 商品详情 | `product_detail` | $2.44 |
| 评价 | `reviews` | $8.00 |
| 店铺资料 | `shop` | $28.81 |
| 商品价格 | `product_price` | $5.56 |
| 全部 SKU 与价格 | `skus` | $2.44 |
| 商品介绍详情图 | `description_images` | $8.00 |
| 问题列表 | `questions` | $2.44 |
| 问题下的回答 | `question_answers` | $2.44 |
| 店铺概况 | `shop_info` | $2.44 |

每个接口的参数和返回字段：<https://everyinfra.com/jd-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=jd_zh_all>

### 返回字段

下面是这 4 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `search`（关键词搜索）

| 字段 | 含义 |
|---|---|
| `item_id` | 京东商品数字 ID；search 可把它直接交给详情、评价或价格能力。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `price` | 价格数值，不含货币符号；币种见 currency。 |
| `currency` | 价格币种代码（如 CNY、USD）。 |
| `review_count` | 搜索列表上的评价数，整数（search）：把京东显示的约数文本转成数字，「2万+」→ 20000，「500+」→ 500；带「+」时是下限。 |
| `review_count_display` | 京东搜索列表上显示的评价数原文（search），如「2万+」，原样返回；列表没给这个文本时不返回此列。 |
| `good_rate` | 京东公开的好评率百分比。 |
| `shop_id` | 京东店铺数字 ID。 |
| `shop_name` | 公开店铺名称。 |
| `shop_url` | 京东店铺公开页面。 |
| `is_jd_self` | 是否为京东自营商品。 |
| `category_ids` | 京东类目 ID 路径。 |
| `image_url` | 图片链接：search、product_detail、shop、skus 里是商品主图（封面）；description_images 里是这一行的那张详情图（京东图床的 https 原图）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/jd-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=jd_zh_fields_search>

#### `product_detail`（商品详情）

| 字段 | 含义 |
|---|---|
| `item_id` | 京东商品数字 ID；search 可把它直接交给详情、评价或价格能力。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `price_display` | 京东页面显示的价格原文；可能因登录或会员条件被遮罩。 |
| `price_masked` | 详情页价格是否被京东遮罩；为 true 时不要把 price_display 当精确成交价。 |
| `currency` | 价格币种代码（如 CNY、USD）。 |
| `available` | 采集时是否可售（product_detail、product_price、shop 的商品行）；缺货时为 false，null 表示页面没给。 |
| `shop_id` | 京东店铺数字 ID。 |
| `shop_name` | 公开店铺名称。 |
| `shop_url` | 京东店铺公开页面。 |
| `category_id` | 商品所在的京东末级类目 ID（product_detail）。 |
| `stock` | 京东页面公开的库存数量；null 表示页面没给，不是 0。 |
| `stock_state` | 京东公开的库存状态码。 |
| `color` | 京东页面上这个 SKU 的颜色（或外观）属性值。 |
| `weight` | 京东页面上的商品重量原文（product_detail）；null 表示页面没写。 |
| `image_url` | 图片链接：search、product_detail、shop、skus 里是商品主图（封面）；description_images 里是这一行的那张详情图（京东图床的 https 原图）。 |
| `image_urls` | 商品图集链接列表（含主图，按京东页面上的顺序）；单数 image_url 是其中第一张。 |
| `brand` | 商品品牌。 |
| `model` | 商品型号。 |
| `upc` | 商品条码（UPC/EAN）；null 表示页面未提供。 |
| `warranty` | 保修说明原文。 |
| `product_area` | 产地。 |
| `is_jd_express` | 是否由京东物流配送。 |
| `variant_count` | 变体（SKU）数量；null 表示无变体或未提供。 |
| `variants` | 变体列表，每项含名称、SKU、价格、库存状态等；null 表示无变体或未提供。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/jd-api/product_detail?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=jd_zh_fields_product_detail>

#### `product_price`（商品价格）

| 字段 | 含义 |
|---|---|
| `item_id` | 京东商品数字 ID；search 可把它直接交给详情、评价或价格能力。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `price` | 价格数值，不含货币符号；币种见 currency。 |
| `currency` | 价格币种代码（如 CNY、USD）。 |
| `available` | 采集时是否可售（product_detail、product_price、shop 的商品行）；缺货时为 false，null 表示页面没给。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/jd-api/product_price?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=jd_zh_fields_product_price>

#### `reviews`（评价）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `item_id` | 京东商品数字 ID；search 可把它直接交给详情、评价或价格能力。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `rating` | 评分。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `color` | 京东页面上这个 SKU 的颜色（或外观）属性值。 |
| `useful_count` | 这条评价被其他买家点「有用」的次数（reviews）。 |
| `images` | 图片链接数组，按平台展示顺序；没有图片时不出现这个字段。 |
| `author_name` | 评价人昵称，按京东页面原样返回（京东可能已部分打码）。 |
| `author_avatar_url` | 评价人头像链接。 |
| `author_is_plus` | 评价人是否为京东 PLUS 会员。 |
| `buy_count` | 评价人购买该商品的次数（页面显示的「购买 N 次」。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `next_page_token` | 翻页令牌：作为下一次请求的 page_token 原样传回取下一页（其余参数不变，24 小时内有效，只能用于同一个商品）；同一页每行的值相同，响应顶层也有同一个 next_page_token。 |
| `rating_scale` | 上一列 `rating` 的满分。 |

完整参数和字段：<https://everyinfra.com/jd-api/reviews?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=jd_zh_fields_reviews>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 4 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py search 咖啡机 --out items.csv` | 2026-11-21 09:20 | 5 | $0.002472 |
| `python main.py item <item_id> --out item.json` | 2026-11-21 09:21 | 1 | $0.002444 |
| `python main.py price <item_id>` | 2026-11-21 09:21 | 1 | $0.005556 |
| `python main.py reviews <item_id> --out reviews.csv` | 2026-11-21 09:21 | 10 | $0.008000 |

`product_detail` 返回的一条（标题、店铺字段和打码的展示价 `price_display` 没放进来）：

```json
{
  "item_id": "100107723113",
  "currency": "CNY",
  "available": false,
  "stock_state": "out_of_stock",
  "color": "【灰金】一键奶咖|6款冷热饮品",
  "weight": "10.05kg",
  "brand": "飞利浦（PHILIPS）",
  "model": "EP3341",
  "warranty": "2年质保",
  "product_area": "中国",
  "variant_count": 3
}
```

## English

This repo reads public JD.com data with Python or curl. You can search products by keyword and read product details, the current price, and buyer reviews. You need one EveryInfra API key and no platform account or cookie. These 4 capabilities cost $2.44 to $8.00 per 1,000 calls, and failed calls are not charged. All 10 capabilities: <https://everyinfra.com/en/jd-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=jd_en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/china-ecommerce-api.git
cd china-ecommerce-api/jd
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py search 咖啡机 --out items.csv
python main.py item <item_id> --out item.json
python main.py price <item_id>
python main.py reviews <item_id> --out reviews.csv
```

- For `item`, `price`, and `reviews`, use the numeric `item_id` from a `search` result.
- `search` returns 5 rows by default; set `limit` for 1 to 30 per call. Every 5 rows count as one call. Page on with `next_page_token` or `page`, up to 150 results.
- `price` returns the current `price` and its `currency`.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=jd_en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"jd","action":"search","params":{"keyword":"咖啡机"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `product_detail`, `product_price`, and `reviews` are in [examples/curl.sh](examples/curl.sh).

### Price

| `action` | Per 1,000 calls |
|---|---|
| `search` | $2.47 |
| `product_detail` | $2.44 |
| `product_price` | $5.56 |
| `reviews` | $8.00 |

- Billing is per call, about $0.0024 to $0.0080 each. Failed calls, parameter errors and authentication failures are not charged, and neither are empty results.
- `search` is billed by the rows you ask for: every 5 rows count as one call, and blocks that come back with no rows are not charged.
- Prices for the other 3 JD.com capabilities are on the platform page: <https://everyinfra.com/en/jd-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=jd_en_pricing>

### All endpoints and prices

10 endpoints are live, with prices as of 2026-12-14. To call one that the example does not use, keep the same URL and change `action`.

| Endpoint | `action` | Per 1,000 calls |
|---|---|---|
| Search | `search` | $2.47 |
| Product details | `product_detail` | $2.44 |
| Reviews | `reviews` | $8.00 |
| Shop | `shop` | $28.81 |
| Product price | `product_price` | $5.56 |
| All SKUs with prices | `skus` | $2.44 |
| Description images | `description_images` | $8.00 |
| Questions | `questions` | $2.44 |
| Answers to a question | `question_answers` | $2.44 |
| Shop details | `shop_info` | $2.44 |

Parameters and fields for each endpoint: <https://everyinfra.com/en/jd-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=jd_en_all>

### Fields

These are the fields that the 4 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `search` (keyword search)

| Field | Meaning |
|---|---|
| `item_id` | JD numeric product ID. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `price` | Price as a number without a currency symbol; see currency. |
| `currency` | Currency code of the price (for example CNY, USD). |
| `review_count` | Review count as an integer (search), parsed from the approximate text JD shows in search results: 20k+ becomes 20000 and 500+ becomes 500; a trailing + makes it a lower bound. |
| `review_count_display` | Review count text exactly as JD shows it in search results (search): Chinese source text, such as JD's wording for 20k+. |
| `good_rate` | Public positive-review percentage shown by JD. |
| `shop_id` | JD numeric shop ID. |
| `shop_name` | Public shop name. |
| `shop_url` | Public JD shop page. |
| `is_jd_self` | Whether this is a JD self-operated (JD.com retail) product. |
| `category_ids` | JD category ID path. |
| `image_url` | Image URL: in search, product_detail, shop and skus it is the product's main (cover) image; in description_images it is the description image of that row (the full-size https image on JD's image host). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/jd-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=jd_en_fields_search>

#### `product_detail` (product details)

| Field | Meaning |
|---|---|
| `item_id` | JD numeric product ID. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `price_display` | Price string exactly as shown on the JD page; may be masked by login or membership conditions. |
| `price_masked` | Whether JD masked the price on the detail page. |
| `currency` | Currency code of the price (for example CNY, USD). |
| `available` | Whether the item could be bought when it was read (product_detail, product_price and shop rows); false when out of stock, null when the page did not say. |
| `shop_id` | JD numeric shop ID. |
| `shop_name` | Public shop name. |
| `shop_url` | Public JD shop page. |
| `category_id` | JD leaf category ID of the product (product_detail). |
| `stock` | Stock quantity JD shows publicly; null means the page did not give one, not zero. |
| `stock_state` | Public JD stock status code. |
| `color` | This SKU's color (or finish) as shown on the JD page. |
| `weight` | Product weight as written on the JD page (product_detail); null when the page gives none. |
| `image_url` | Image URL: in search, product_detail, shop and skus it is the product's main (cover) image; in description_images it is the description image of that row (the full-size https image on JD's image host). |
| `image_urls` | Product gallery image URLs (cover included, in the order shown on the JD page). |
| `brand` | Product brand. |
| `model` | Product model number. |
| `upc` | Product barcode (UPC/EAN). null when the page does not provide one. |
| `warranty` | Warranty terms, as written on the page. |
| `product_area` | Place of origin. |
| `is_jd_express` | Whether the item ships via JD Logistics. |
| `variant_count` | Number of variants (SKUs). null when there are none or it is not provided. |
| `variants` | Variant list. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/jd-api/product_detail?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=jd_en_fields_product_detail>

#### `product_price` (product price)

| Field | Meaning |
|---|---|
| `item_id` | JD numeric product ID. |
| `url` | Link to the record on the platform. |
| `price` | Price as a number without a currency symbol; see currency. |
| `currency` | Currency code of the price (for example CNY, USD). |
| `available` | Whether the item could be bought when it was read (product_detail, product_price and shop rows); false when out of stock, null when the page did not say. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/jd-api/product_price?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=jd_en_fields_product_price>

#### `reviews` (reviews)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `item_id` | JD numeric product ID. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `rating` | Rating. **The scale varies by platform**: rating_scale on the same row gives the maximum (usually 5; Booking, Douban, iQIYI and NAVER use 10). |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `color` | This SKU's color (or finish) as shown on the JD page. |
| `useful_count` | How many other shoppers marked this review as useful (reviews). |
| `images` | Array of image links in the platform's display order; absent when there are no images. |
| `author_name` | Reviewer nickname, returned as JD shows it (JD may already partially mask it). |
| `author_avatar_url` | Reviewer avatar URL. |
| `author_is_plus` | Whether the reviewer is a JD PLUS member. |
| `buy_count` | How many times the reviewer bought this item, as the page shows ('purchased N times'). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `next_page_token` | Page token: pass it back unchanged as `page_token`, with the other parameters the same, to fetch the next page; valid for 24 hours and only for the same product. |
| `rating_scale` | Maximum of rating in the same row: 5 for five-star scales, 10 for ten-point scales. |

All parameters and fields: <https://everyinfra.com/en/jd-api/reviews?utm_source=github&utm_medium=example_repo&utm_campaign=china-ecommerce-api&utm_content=jd_en_fields_reviews>

### Tested

Before release, we ran the 4 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py search 咖啡机 --out items.csv` | 2026-11-21 09:20 | 5 | $0.002472 |
| `python main.py item <item_id> --out item.json` | 2026-11-21 09:21 | 1 | $0.002444 |
| `python main.py price <item_id>` | 2026-11-21 09:21 | 1 | $0.005556 |
| `python main.py reviews <item_id> --out reviews.csv` | 2026-11-21 09:21 | 10 | $0.008000 |
