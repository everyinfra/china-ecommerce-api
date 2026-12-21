# 拼多多 API 示例（Pinduoduo API — 15 Sync Endpoints）

只需一把 EveryInfra API Key，免 Cookie 直接调用拼多多 **15 个实时同步（sync）接口**，涵盖商品搜索、详情、评价、百亿补贴校验、实时畅销榜、限时秒杀与店铺信息。

- 完整接口文档与在线调试：<https://everyinfra.com/en/pinduoduo-api?ref=d1-pdd-wf-b1>
- 获取 API Key：<https://everyinfra.com/app?ref=d1-pdd-wf-b1>

## 快速开始

```bash
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>

python main.py search 蓝牙耳机 --out items.csv
python main.py shop-products 902184 --out shop_items.json
python main.py reviews 684521903412 --out reviews.csv
python main.py subsidy 684521903412 684521903413
python main.py shop 123456 --out shop.json
python main.py trending --limit 20 --out trending.csv
```

## 全部 15 个实时同步接口（USD / 1,000 次）

| 接口 (`action`) | 用途 | 必填参数 | 价格 (USD / 1K) |
|---|---|---|---|
| `search` | 关键词搜索商品 | `keyword` | `$5.56` |
| `shop_products` | 店铺在售商品列表与价格 | `shop_id` | `$5.56` |
| `reviews` | 商品买家评价 | `product_id` | `$16.67` |
| `subsidy_check` | 批量百亿补贴资格校验 | `product_ids` | `$6.00` |
| `shop_info` | 店铺评分与基础信息 | `shop_id` | `$6.00` |
| `trending_searches` | 平台实时热搜词 | — | `$3.00` |
| `search_suggest` | 搜索下拉联想词 | `keyword` | `$3.00` |
| `categories` / `selection_categories` / `channels` | 类目与频道列表 | — | `$3.00` |
| `home_feed` | 首页推荐流 | — | `$10.00` |
| `subsidy_products` / `flash_sales` / `live_ranking` / `channel_feed` | 百亿补贴商品池、限时秒杀、实时畅销榜、频道流 | `channel`（仅 `channel_feed`） | `$30.00` |
