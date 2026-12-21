"""拼多多 API 示例（Pinduoduo API in Python — 15 sync endpoints, no cookies required）。

  python main.py search 咖啡机 --out items.csv               # 按关键词搜商品 ($5.56/1K)
  python main.py shop-products 902184 --out shop_items.json # 店铺商品列表 ($5.56/1K)
  python main.py reviews 684521903412 --out reviews.csv     # 商品评价 ($16.67/1K)
  python main.py subsidy 684521903412 684521903413          # 百亿补贴校验 ($6.00/1K)
  python main.py shop 123456 --out shop.json                # 店铺信息 ($6.00/1K)
  python main.py trending --limit 20 --out trending.csv     # 实时热搜词 ($3.00/1K)
"""
import argparse

from everyinfra import fetch, report


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("search", help="按关键词搜商品 / search Pinduoduo products by keyword")
    s.add_argument("keyword")
    s.add_argument("--sort", help="排序方式 / optional sort order")

    d = sub.add_parser("shop-products", help="店铺在售商品 / shop products by shop_id")
    d.add_argument("shop_id")

    r = sub.add_parser("reviews", help="商品评价 / buyer reviews by product_id")
    r.add_argument("product_id")
    r.add_argument("--filter", help="评价筛选条件 / optional review filter")

    sub_chk = sub.add_parser("subsidy", help="百亿补贴校验 / check 10B Subsidy status for product_ids")
    sub_chk.add_argument("product_ids", nargs="+")

    sh = sub.add_parser("shop", help="店铺信息 / shop profile by shop_id")
    sh.add_argument("shop_id")

    tr = sub.add_parser("trending", help="实时热搜词 / trending searches")
    tr.add_argument("--limit", type=int, default=20)

    for x in (s, d, r, sub_chk, sh, tr):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "search":
        params = {"keyword": a.keyword, **({"sort": a.sort} if a.sort else {})}
        rows, charged = fetch("search", params)
    elif a.cmd == "shop-products":
        rows, charged = fetch("shop_products", {"shop_id": a.shop_id})
    elif a.cmd == "reviews":
        params = {"product_id": a.product_id, **({"filter": a.filter} if a.filter else {})}
        rows, charged = fetch("reviews", params)
    elif a.cmd == "subsidy":
        rows, charged = fetch("subsidy_check", {"product_ids": a.product_ids})
    elif a.cmd == "shop":
        rows, charged = fetch("shop_info", {"shop_id": a.shop_id})
    else:
        rows, charged = fetch("trending_searches", {"limit": a.limit})
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
