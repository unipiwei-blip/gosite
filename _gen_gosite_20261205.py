# -*- coding: utf-8 -*-
"""2026-12-05 极站两篇六维度案例讲解文章，更新 hub/news/sitemap/llms。"""
from pathlib import Path
import re, json

ROOT = Path(__file__).resolve().parent
TPL = ROOT / 'article-law-firm-case-20261204.html'
D = '2026-12-05'
OLD_SLUG = 'article-law-firm-case-20261204.html'
OLD_TITLE = '法诚律师团队官网六维度案例讲解：AI建站把专业分享做成可信入口'
OLD_DESC = '以法诚律师团队官网为样本，按构思定位、框架结构、风格配色、SEO、GEO、CRO 六维度拆解专业服务官网的内容分层与询盘路径。'
OLD_KEYS = '极站 · AI 建站,极站,AI建站,快速建站,官网当天上线,网站快速收录,SEO-GEO优化,案例讲解,法诚律师团队'

ARTICLES = [
 dict(
  slug='article-restaurant-chain-case-20261205.html',
  title='餐饮连锁官网六维度案例讲解：极站AI建站把门店信息做成转化入口',
  desc='以一家珠三角餐饮连锁品牌的官网需求为样本，按构思定位、框架结构、风格配色、SEO、GEO、CRO 六维度拆解门店信息、菜单与加盟入口的安排方式。',
  keywords='极站,AI建站,快速建站,官网当天上线,网站快速收录,SEO-GEO优化,跨境极站,餐饮连锁官网,六维度案例',
  cover='cover-color.png', cover_alt='餐饮连锁官网六维度案例封面',
  lead='据中国互联网络信息中心第55次《中国互联网络发展状况统计报告》，截至2024年12月我国网民规模达11.18亿，互联网普及率79.7%。用户先在搜索与 AI 问答里确认门店、菜单与营业时间，再到店消费，已经成为餐饮品牌的日常。极站 · AI 建站以一家珠三角餐饮连锁品牌的官网需求为样本，按构思定位、框架结构、风格配色、SEO、GEO、CRO 六个维度拆解：门店信息不是附属栏目，而是把搜索意图接到到店动作的核心入口。',
  notice='餐饮官网的价值不在视觉热闹，而在让顾客快速确认门店、菜单与到店路径。',
  body='''<h3>一、构思定位：先确定访客要完成什么</h3><p>餐饮连锁官网的访客大致分三类：找最近门店与营业时间的顾客、查看菜单与价格的顾客、咨询加盟与合作的经营主体。三类意图差别很大，如果首页只放品牌故事，顾客就得反复跳转。现象是很多餐饮官网把门店信息藏在页脚，原因是把官网当成品牌海报；影响是搜索来了流量却在第一步流失。判断是：定位阶段就要把“找店—看菜单—到店或咨询”定为首页主线，品牌介绍退到辅助层。极站在快速建站时通常先画这张意图清单，再决定页面顺序。</p>
<h3>二、框架结构：门店页与菜单页分开承载</h3><p>稳定层包含品牌介绍、门店列表与加盟说明，更新层包含新品、活动与季节性菜单。门店页按城市与商圈分组，每家门店独立承载地址、电话、营业时间、停车与导航说明；菜单页按品类分组，避免把价格与图片堆在首页。两层分开之后，新增一家门店只需复用既有模板，不必改动导航结构。官网当天上线的关键不是少写代码，而是提前把这类可复用结构定好。</p>
<h3>三、风格配色：让菜单信息先读得清</h3><p>餐饮品牌常用暖色刺激食欲，但正文仍应使用高对比度的深色文字与浅色底，菜品图片完整展示、不做裁切，避免关键菜单信息被压在图片上。移动端占比较高，门店地址与电话要能直接复制或拨打，按钮层级保持统一。色彩可以强化记忆，却不能替代可读性；对需要边走边看的顾客来说，字号与行距比装饰更实际。</p>
<h3>四、SEO：每家门店都有独立可索引地址</h3><p>把城市名、商圈名与门店类型写进标题，例如“天河商圈门店｜营业时间与导航说明”，让搜索意图与页面内容对应。门店页使用规范链接、独立摘要与面包屑，站点地图按更新频率收录新页面，为网站快速收录提供可抓取的路径。据公开资料，schema.org 提供 Restaurant、BreadcrumbList 等词汇表，用于说明场所类型与页面层级；结构化数据与正文一致时，机器才更容易理解页面归属。</p>
<h3>五、GEO：把问答写成可引用的事实段落</h3><p>生成式引擎更倾向摘引含具体地点、时间与操作方式的句子。门店页可用“某店在某商圈、营业时间为某时段、地铁某出口步行可达”这样的陈述，而不是“交通便利、服务周到”。FAQ 直接覆盖顾客真实问题：停车是否收费、是否支持预约、外带与堂食菜单是否一致。把事实写清楚，既服务 AI 问答，也服务到店前的顾客。</p>
<h3>六、CRO：把到店动作放在最短路径上</h3><p>转化入口不宜只放在首页首屏。顾客看完门店信息后，旁边就应有导航与电话；看完菜单后，应能看到下单或到店提示；加盟咨询则单独进入联系页，避免与顾客入口混在一起。据公开资料，谷歌 Core Web Vitals 以最大内容绘制不超过2.5秒、交互到下一次绘制不超过200毫秒、累积布局偏移不超过0.1作为体验参考。页面轻、跳转少，本来就属于转化设计的一部分，而不是上线后的优化补丁。</p>
<h3>需要注意什么：三个常见问答</h3><p>问：菜单图片要不要全部做成图片？答：关键菜名与价格应保留为文字，图片用于补充，便于检索与无障碍阅读。问：连锁门店很多，是否都要建独立页？答：有稳定搜索需求的门店优先建页，短期快闪店可合并到活动页。问：加盟入口会影响顾客体验吗？答：分开路径即可，咨询表单放在经营合作栏目，不与顾客导航混杂。</p>
<h3>趋势判断与可执行建议</h3><p>趋势判断：餐饮官网正在从品牌展示页转向门店与菜单的结构化数据中心，搜索与 AI 问答都更看重可核对的地点与时间。可执行建议有三条：其一，先列意图清单，确定找店、看菜单、咨询加盟三类页面归属；其二，为门店与菜品分别建立独立地址和问答式小标题；其三，按六维度逐项核对新页面，尤其检查结构化数据是否与正文一致。极站把六维度讲解作为 AI建站 的交付项之一，让官网当天上线之后仍能持续积累可被找到的门店内容。</p>''',
  outro='极站把六维度讲解作为 AI建站 的交付项之一：标准版 998 元/年、尊享版 2980 元/年、跨境极站 5980 元/站点，均按页面类型配置标题、摘要与结构化数据。官网当天上线只是起点，网站快速收录与持续更新同样重要。',
 ),
 dict(
  slug='article-vocational-training-case-20261205.html',
  title='职业培训机构官网六维度案例讲解：AI建站把课程与资质做成可信证据',
  desc='以一家东莞职业培训机构的官网建设需求为样本，按构思定位、框架结构、风格配色、SEO、GEO、CRO 六维度拆解课程介绍、师资资质与咨询路径。',
  keywords='极站,AI建站,快速建站,官网当天上线,网站快速收录,SEO-GEO优化,职业培训机构官网,六维度案例,GEO优化',
  cover='cover-multilang.png', cover_alt='职业培训机构官网六维度案例封面',
  lead='新修订的《中华人民共和国职业教育法》自2022年5月1日起施行，明确职业教育与普通教育具有同等重要地位。在政策背景之外，学员与企业在选择培训机构时更关心课程是否对应岗位、师资是否有可查资质、报名后如何咨询。极站 · AI 建站以一家东莞职业培训机构的官网需求为样本，按构思定位、框架结构、风格配色、SEO、GEO、CRO 六个维度拆解：培训机构官网的可信度，来自可查的课程与资质证据，而不是密集的宣传语。',
  notice='培训机构官网要先回答课程讲什么、谁来讲、学完能做什么，再谈报名转化。',
  body='''<h3>一、构思定位：把学员与企业的不同问题分开</h3><p>个人学员关注课程内容、上课时间、费用与证书说明；企业客户关注岗位匹配、定制培训与合作流程。现象是很多机构官网把两类受众混在同一个首页，原因是模板里只留了一个“立即报名”按钮；影响是企业客户读不到合作路径，个人学员又嫌信息太杂。判断是：首页用两条入口分流，个人咨询与企业合作各自承接。极站做快速建站时，通常先确认受众分岔，再安排栏目，避免后期改版。</p>
<h3>二、框架结构：稳定层放资质，更新层放课程</h3><p>机构介绍、师资资质、合作流程属于稳定层，课程介绍、开班计划与学员活动属于更新层。课程页按岗位方向分组，每门课独立写明培训目标、课时安排、适用人群与报名方式；师资页则展示可公开核验的执业资格与从业经历，不夸大头衔。两层分开后，新增课程只需复制模板并填写字段，官网当天上线后的日常维护才有秩序。</p>
<h3>三、风格配色：克制用色服务长文阅读</h3><p>培训课程介绍往往包含较多文字，页面宜采用浅底深字，主色用于控制按钮与栏目提示，强调色不宜大面积铺开。课程表与开班日期用表格呈现，移动端改为纵向列表，避免横向滚动。图片完整显示、不裁切师资证书或课堂现场，让证据本身说话。可读性与信息密度之间的平衡，比视觉冲击力更能影响咨询意愿。</p>
<h3>四、SEO：课程页对应明确的搜索意图</h3><p>标题采用“课程方向＋城市＋机构类型”的结构，例如“东莞数据分析培训课程｜课时与开班安排”，避免所有页面都堆同一个机构名。每门课程有独立地址、摘要、规范链接与面包屑，站点地图与课程分类页相互衔接，便于搜索引擎发现新增内容，也为网站快速收录提供路径。据公开资料，schema.org 提供 Course、Organization 与 BreadcrumbList 等词汇表，用于说明课程、主体与页面层级；标注与正文一致才有意义。</p>
<h3>五、GEO：把资质与课程写成可引用段落</h3><p>生成式引擎更倾向摘引含时间、条件与边界的陈述句。课程页可写成“某方向课程共多少课时、面向什么岗位、开班时间如何安排”，问答式小标题直接覆盖常见问题：是否为零基础、是否提供试听、证书由谁颁发。资质信息只写可公开核验的内容，避免模糊表述。把事实写成短段落，既利于机器提取，也减少学员到咨询环节才发现不匹配的返工。</p>
<h3>六、CRO：让咨询门槛降到最低</h3><p>学员通常在看完课程详情后才会决定咨询，因此表单应紧随课程页出现，字段只保留姓名、联系方式与关注方向；企业合作则单独设置入口，收集岗位需求与培训人数即可。据公开资料，谷歌 Core Web Vitals 以最大内容绘制不超过2.5秒、交互到下一次绘制不超过200毫秒、累积布局偏移不超过0.1作为体验参考；静态页面与精简脚本能减少加载等待，也降低放弃咨询的概率。</p>
<h3>需要注意什么：三个常见问答</h3><p>问：课程效果能不能写成承诺？答：不宜作结果承诺，写清课程内容、课时与适用人群更稳妥。问：师资资质如何展示？答：只展示可公开核验的信息，并保留证书编号或查询路径。问：课程页越多越好吗？答：每页对应一个明确搜索意图、给出可核对信息，比批量复制更有价值。</p>
<h3>趋势判断与可执行建议</h3><p>趋势判断：职业教育信息正在从平台聚合转向机构官网可核验，学员与企业都会先查证再咨询，SEO 与 GEO 的共同底座是清楚的事实。可执行建议有三条：其一，先划分个人与企业两条咨询路径；其二，为课程与师资分别建立独立页面和问答式小标题；其三，按六维度逐项核对新页面，特别是课程字段与结构化数据的一致性。极站把六维度讲解作为 AI建站 的交付项之一，让官网当天上线之后仍能持续积累可信内容。</p>''',
  outro='极站把六维度讲解作为 AI建站 的交付项之一：标准版 998 元/年、尊享版 2980 元/年、跨境极站 5980 元/站点，均按页面类型配置标题、摘要与结构化数据。官网当天上线只是起点，网站快速收录与持续更新同样重要。',
 ),
]


def sub(pat, repl, s, flags=0):
    return re.sub(pat, lambda m: repl, s, count=1, flags=flags)


def build(a):
    s = TPL.read_text(encoding='utf-8')
    url = 'https://www.gosite.com.cn/' + a['slug']
    s = s.replace(OLD_SLUG, a['slug'])
    s = s.replace(OLD_TITLE, a['title'])
    s = s.replace(OLD_DESC, a['desc'])
    s = s.replace('以法诚律师团队官网为样本，按构思定位、框架结构、风格配色、SEO、GEO、CRO 六维度拆解专业服务官网的内容分层与询盘', a['desc'])
    s = s.replace(OLD_KEYS, a['keywords'])
    s = s.replace('2026-12-04', D)
    s = s.replace('assets/img/covers/cover-layout.png', 'assets/img/covers/' + a['cover'])
    s = s.replace('法诚律师团队官网六维度案例讲解 封面图', a['cover_alt'])
    s = sub(r'<h1 style="font-size:clamp\(26px,3\.6vw,40px\)">.*?</h1><p>.*?</p></div></section>',
            f'<h1 style="font-size:clamp(26px,3.6vw,40px)">{a["title"]}</h1><p>{a["lead"]}</p></div></section>', s, flags=re.S)
    s = sub(r'<div class="prose-block reveal article-notice">.*?</div>',
            f'<div class="prose-block reveal article-notice">{a["notice"]}</div>', s, flags=re.S)
    s = sub(r'<div class="article-body">.*?</div>\s*<div class="pill-row',
            '<div class="article-body">' + a['body'] + '</div>\n<div class="pill-row"', s, flags=re.S)
    s = sub(r'<p class="article-outro">.*?</p>', f'<p class="article-outro">{a["outro"]}</p>', s, flags=re.S)
    s = s.replace('<title>' + a['title'] + ' | 极站 · AI 建站</title>', '<title>' + a['title'] + ' | 极站 · AI 建站</title>')
    body = re.search(r'<div class="article-body">(.*?)</div>\s*<div class="pill-row', s, re.S).group(1)
    cn = len(re.findall(r'[\u4e00-\u9fff]', body))
    print(a['slug'], '正文中文字数', cn)
    assert 1200 <= cn <= 1800, f'字数越界 {a["slug"]}: {cn}'
    assert '999' not in s and 'www.gosite.com/' not in s and 'www.gosite.com<' not in s
    assert '<link rel="canonical" href="' + url in s
    assert 'text-indent:2em' in ROOT.joinpath('assets/css/style.css').read_text(encoding='utf-8')
    assert '作者' not in s.split('<div class="article-body">')[0]
    (ROOT / a['slug']).write_text(s, encoding='utf-8')


def card(a, pager, cat, date):
    return (f'<article class="article-card reveal" data-pager-item="{pager}" data-cat="{cat}" data-date="{D}">\n'
            f'<a class="article-cover" href="{a["slug"]}"><img src="assets/img/covers/{a["cover"]}" alt="{a["title"]} 封面图" loading="lazy"></a>\n'
            f'<span class="article-cat">案例讲解</span><h3><a href="{a["slug"]}">{a["title"]}</a></h3><p>{a["desc"]}</p>\n'
            f'<div class="article-meta"><time class="article-time" datetime="{D}">{D}</time> · 案例讲解 · AI建站 · 六维度 · SEO与GEO</div>\n'
            f'<a class="btn btn-ghost btn-sm" href="{a["slug"]}">阅读全文</a></article>')


for a in ARTICLES:
    build(a)

# hub.html：案例讲解卡片置顶
p = ROOT / 'hub.html'
s = p.read_text(encoding='utf-8')
anchor = '<div class="article-grid">'
assert anchor in s
s = s.replace(anchor, anchor + ''.join(card(a, 'hub', 'case', D) for a in ARTICLES), 1)
p.write_text(s, encoding='utf-8')
print('hub.html 更新')

# news.html：建站观察列表入口
p = ROOT / 'news.html'
s = p.read_text(encoding='utf-8')
anchor = '<div class="pager" data-pager="news" data-per-page="3"><div class="article-grid">'
assert anchor in s
s = s.replace(anchor, anchor + ''.join(card(a, 'news', 'insight', D) for a in ARTICLES), 1)
p.write_text(s, encoding='utf-8')
print('news.html 更新')

# sitemap.xml + sitemap.html + llms.txt
p = ROOT / 'sitemap.xml'
s = p.read_text(encoding='utf-8')
entries = ''
for a in ARTICLES:
    u = 'https://www.gosite.com.cn/' + a['slug']
    entries += (f'  <url><loc>{u}</loc><xhtml:link rel="alternate" hreflang="zh-CN" href="{u}"/>'
                f'<xhtml:link rel="alternate" hreflang="x-default" href="https://www.gosite.com.cn/"/>'
                f'<lastmod>{D}</lastmod><changefreq>weekly</changefreq><priority>0.8</priority></url>\n')
s = s.replace('</urlset>', entries + '</urlset>', 1)
p.write_text(s, encoding='utf-8')
print('sitemap.xml 新URL:', all('https://www.gosite.com.cn/' + a['slug'] in s for a in ARTICLES))

p = ROOT / 'sitemap.html'
s = p.read_text(encoding='utf-8')
anchor = '<h3>案例讲解</h3><ul>'
items = ''.join(f'<li><a href="{a["slug"]}">{a["title"]}</a></li>' for a in ARTICLES)
if anchor in s and ARTICLES[0]['slug'] not in s:
    s = s.replace(anchor, anchor + items, 1)
p.write_text(s, encoding='utf-8')
print('sitemap.html 新链接:', all(a['slug'] in s for a in ARTICLES))

p = ROOT / 'llms.txt'
s = p.read_text(encoding='utf-8')
lines = ''.join(f'- [{a["title"]}](https://www.gosite.com.cn/{a["slug"]}): {a["desc"]}\n' for a in ARTICLES)
if ARTICLES[0]['slug'] not in s:
    s += '\n' + lines
p.write_text(s, encoding='utf-8')
print('llms.txt 更新')
