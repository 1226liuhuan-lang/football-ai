
from flask import Flask, render_template_string
from datetime import datetime
import random

app = Flask(__name__)

matches = [
    {
        "league":"英超",
        "match":"阿森纳 vs 热刺",
        "recommend":"主胜",
        "score":"2:1",
        "risk":"低",
        "style":"控场局"
    },
    {
        "league":"欧冠",
        "match":"拜仁 vs 巴黎",
        "recommend":"大球",
        "score":"3:2",
        "risk":"中",
        "style":"对攻局"
    },
    {
        "league":"西甲",
        "match":"皇家社会 vs 巴列卡诺",
        "recommend":"平局",
        "score":"1:1",
        "risk":"高",
        "style":"拉扯局"
    }
]

HTML = """
<!DOCTYPE html>
<html lang="zh">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>AI足球在线分析平台</title>

<style>
body{
    margin:0;
    background:#020617;
    color:white;
    font-family:Arial;
}

.header{
    background:#111827;
    padding:18px;
    text-align:center;
    font-size:24px;
    font-weight:bold;
}

.container{
    padding:15px;
    padding-bottom:90px;
}

.card{
    background:#111827;
    border-radius:18px;
    padding:18px;
    margin-bottom:18px;
}

.title{
    font-size:18px;
    margin-bottom:10px;
    font-weight:bold;
}

.big{
    font-size:28px;
    font-weight:bold;
}

.match{
    font-size:22px;
    margin:12px 0;
    font-weight:bold;
}

.row{
    display:flex;
    gap:10px;
    margin-top:10px;
}

.tag{
    flex:1;
    text-align:center;
    background:#1e293b;
    padding:10px;
    border-radius:12px;
}

.green{background:#16a34a;}
.yellow{background:#ca8a04;}
.red{background:#dc2626;}

.bottom{
    position:fixed;
    bottom:0;
    left:0;
    right:0;
    background:#111827;
    display:flex;
    justify-content:space-around;
    padding:12px;
}

.menu{
    text-align:center;
    font-size:13px;
}
</style>
</head>

<body>

<div class="header">
⚽ AI足球在线分析平台
</div>

<div class="container">

<div class="card">
<div class="title">📅 今日时间</div>
<div class="big">{{today}}</div>
</div>

<div class="card">
<div class="title">🔥 今日稳胆</div>
<div class="big">{{safe}}</div>
</div>

<div class="card">
<div class="title">📈 AI串子推荐</div>
<div class="big">{{combo}}</div>
</div>

{% for m in matches %}
<div class="card">

<div class="title">{{m.league}}</div>

<div class="match">{{m.match}}</div>

<div class="row">
<div class="tag">推荐：{{m.recommend}}</div>
<div class="tag">{{m.style}}</div>
</div>

<div class="row">
<div class="tag">比分：{{m.score}}</div>

{% if m.risk == "低" %}
<div class="tag green">低风险</div>
{% elif m.risk == "中" %}
<div class="tag yellow">中风险</div>
{% else %}
<div class="tag red">高风险</div>
{% endif %}

</div>

</div>
{% endfor %}

</div>

<div class="bottom">
<div class="menu">🏠<br>首页</div>
<div class="menu">🔥<br>推荐</div>
<div class="menu">📊<br>分析</div>
<div class="menu">🧠<br>复盘</div>
</div>

</body>
</html>
"""

@app.route("/")
def home():
    safe = random.choice(matches)["match"]
    combo = "阿森纳主胜 + 拜仁大球"

    return render_template_string(
        HTML,
        today=datetime.now().strftime("%Y-%m-%d %H:%M"),
        safe=safe,
        combo=combo,
        matches=matches
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
