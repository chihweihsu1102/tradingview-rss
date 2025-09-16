from flask import Flask, Response
import requests
from bs4 import BeautifulSoup
from feedgen.feed import FeedGenerator
from datetime import datetime

app = Flask(__name__)

@app.route("/rss")
def tradingview_rss():
    url = "https://tw.tradingview.com/news/"
    resp = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
    resp.raise_for_status()

    soup = BeautifulSoup(resp.text, "html.parser")

    fg = FeedGenerator()
    fg.title("TradingView 台灣新聞")
    fg.link(href=url, rel="alternate")
    fg.description("非官方 TradingView 新聞 RSS")
    fg.language("zh-TW")

    articles = soup.select("article a[href]")
    for a in articles[:20]:
        link = "https://tw.tradingview.com" + a["href"]
        title = a.get_text(strip=True)

        fe = fg.add_entry()
        fe.title(title)
        fe.link(href=link)
        fe.pubDate(datetime.utcnow())

    rss_str = fg.rss_str(pretty=True)
    return Response(rss_str, mimetype="application/rss+xml")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
