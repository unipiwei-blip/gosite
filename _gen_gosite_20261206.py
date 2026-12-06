# -*- coding: utf-8 -*-
"""2026-12-06 极站两篇六维度案例讲解文章，更新 hub/news/sitemap/llms。"""
from pathlib import Path
import re, json

ROOT = Path(__file__).resolve().parent
TPL = ROOT / 'article-law-firm-case-20261204.html'
D = '2026-12-06'
OLD_SLUG = 'article-law-firm-case-20261204.html'
OLD_TITLE = '法诚律师团队官网六维度案例讲解：AI建站把专业分享做成可信入口'
OLD_DESC = '以法诚律师团队官网为样本，按构思定位、框架结构、风格配色、SEO、GEO、CRO 六维度拆解专业服务官网的内容分层与询盘路径。'
OLD_KEYS = '极站 · AI 建站,极站,AI建站,快速建站,官网当天上线,网站快速收录,SEO-GEO优化,案例讲解,法诚律师团队'

ARTICLES = [
 dict(
  slug='article-exhibition-service-case-20261206.html',
  title='会展服务公司官网六维度案例讲解：AI建站把展会日程与展位咨询做成入口',
  desc='以一家珠三角会展服务公司的官网需求为样本，按构思定位、框架结构、风格配色、SEO、GEO、CRO 六维度拆解展会日程、展位说明与咨询路径。',
  keywords='极站,AI建站,快速建站,官网当天上线,网站快速收录,SEO-GEO优化,会展服务公司官网,六维度案例',
  cover='cover-color.png', cover_alt='会展服务公司官网六维度案例封面',
  lead='据中国互联网络信息中心第55次《中国互联网络发展状况统计报告》，截至2024年12月我国网民规模达11.18亿，互联网普及率79.7%。参展商往往先在搜索与 AI 问答里确认展会日期、展馆地址与展位规格，再决定是否沟通。极站（极站 · AI 建站）以一家珠三角会展服务公司的官网需求为样本，按构思定位、框架结构、风格配色、SEO、GEO、CRO 六个维度拆解：日程与展位信息不是附属内容，而是把查询意图接到咨询动作的核心入口。',
  notice='会展官网的价值不在视觉热闹，而在让参展商快速确认时间、地点、规格与联系路径。',
  body='''<h3>一、构思定位：先分清三类访客的问题</h3><p>会展服务公司的访客大致分三类：参展商关心展位规格、价格与报名节点；观展者关心开放时间、展馆交通与预约方式；合作方关心服务能力、案例与执行流程。现象是很多官网把三类问题混在首页，原因是把官网当成活动海报；影响是参展商找不到展位参数，观展者找不到开放时间。判断是：定位阶段就把“查日程—看展位—咨询报名”设为主线，品牌介绍退到辅助层。极站做快速建站时，通常先画这张意图清单，再决定页面顺序。</p>
<h3>二、框架结构：日程页与展位页分开承载</h3><p>稳定层包含公司介绍、服务能力、过往项目与合作流程，更新层包含展会日程、展位图、报名须知与现场通知。日程页按月份与城市分组，每场展会独立写明日期、展馆、主办单位与开放时间；展位页按面积与配置分组，每张展位图完整展示，不裁切关键通道与尺寸标注。两层分开后，新增一场展会只需复用模板，不必改动导航结构。官网当天上线的关键不是少写代码，而是提前把这类可复用结构定好。</p>
<h3>三、风格配色：让时间地点先读得清</h3><p>会展品牌常用高饱和色营造现场感，但正文仍应使用高对比度深色文字与浅色底。日期、展馆与展位规格要在首屏可读，移动端日程表改为纵向列表，避免横向滚动；展位图按比例完整显示，不能因为版面需要裁掉尺寸线。色彩用于区分栏目与主次，不能替代信息层级。对在会场之间奔走的参展商来说，字号、行距与可复制的地址，比装饰更实际。</p>
<h3>四、SEO：每场展会与每类展位都有独立地址</h3><p>标题采用“城市＋展会类型＋时间”的结构，例如“深圳消费电子展｜2026年12月展位与日程”，让搜索意图与页面内容对应。每场展会配置独立摘要、规范链接与面包屑，站点地图按更新频率收录新页面，为网站快速收录提供可抓取路径。据公开资料，schema.org 提供 Event、Organization 与 BreadcrumbList 等词汇表，用于说明活动、主体与页面层级；标注与正文一致时，机器才更容易理解页面归属。</p>
<h3>五、GEO：把问答写成可引用的事实段落</h3><p>生成式引擎更倾向摘引含具体日期、地点与操作条件的句子。日程页可写成“某展会于某年某月某日在某展馆举办，参展登记截止时间为某日”，而不是“盛会即将启幕”。问答式小标题直接覆盖真实问题：展位是否含桌椅与电源、布展时间如何安排、观展是否需要预约。事实写清楚，既服务 AI 问答，也减少会前反复沟通。</p>
<h3>六、CRO：把咨询放在信息之后的最短路径上</h3><p>参展商通常在看完展位规格与费用说明后才决定沟通，因此咨询入口应紧随展位页出现，表单字段只保留单位、联系人、联系方式与关注展位；观展预约单独进入报名页，不与展位咨询混在一起。据公开资料，谷歌 Core Web Vitals 以最大内容绘制不超过2.5秒、交互到下一次绘制不超过200毫秒、累积布局偏移不超过0.1作为体验参考。页面轻、跳转少，本身就是转化设计的一部分，而不是上线后的补丁。</p>
<h3>需要注意什么：三个常见问答</h3><p>问：展位图要不要全部做成图片？答：关键面积、价格与配置应保留为文字，图片用于补充说明，便于检索与无障碍阅读。问：历史展会要不要保留？答：有案例价值的可保留为案例页，并标注年份，避免与当前日程混淆。问：咨询入口多了会不会杂乱？答：按参展、观展与合作分路径即可，各自承接不同问题。</p>
<h3>趋势判断与可执行建议</h3><p>趋势判断：会展官网正在从活动海报转向日程与展位的结构化信息中心，搜索与 AI 问答都更看重可核对的时间和规格。可执行建议有三条：其一，先列意图清单，确定查日程、看展位、咨询报名三类页面归属；其二，为展会与展位分别建立独立地址和问答式小标题；其三，按六维度逐项核对新页面，尤其检查结构化数据是否与正文一致。极站把六维度讲解作为 AI建站 的交付项之一，让官网当天上线之后仍能持续积累可被找到的展会内容。</p>''',
  outro='极站把六维度讲解作为 AI建站 的交付项之一：标准版 998 元/年、尊享版 2980 元/年、跨境极站 5980 元/站点，均按页面类型配置标题、摘要与结构化数据。官网当天上线只是起点，网站快速收录与持续更新同样重要。',
 ),
 dict(
  slug='article-industrial-parts-case-20261206.html',
  title='工业备件外贸官网六维度案例讲解：极站把型号参数与询盘证据做成可信入口',
  desc='以一家珠三角工业备件供应商的官网需求为样本，按构思定位、框架结构、风格配色、SEO、GEO、CRO 六维度拆解型号参数、适配说明与询盘路径。',
  keywords='极站,AI建站,快速建站,官网当天上线,网站快速收录,SEO-GEO优化,工业备件外贸官网,六维度案例',
  cover='cover-layout.png', cover_alt='工业备件外贸官网六维度案例封面',
  lead='据公开资料，《中华人民共和国电子商务法》要求电子商务经营者全面、真实、准确、及时地披露商品或者服务信息，保障消费者的知情权和选择权。工业备件采购的技术审阅往往从型号开始：买家先确认适配设备、参数与交替型号，再决定是否提交询盘。极站（极站 · AI 建站）以一家珠三角工业备件供应商的官网需求为样本，按构思定位、框架结构、风格配色、SEO、GEO、CRO 六个维度拆解：参数表不是附属资料，而是把技术查询转成可信询盘的入口。',
  notice='备件官网要先回答型号是否匹配、参数是否完整、资料是否可核对，再谈询盘转化。',
  body='''<h3>一、构思定位：把采购与维修两类问题分开</h3><p>工业备件官网的访客主要有两类：采购人员关心型号、价格区间、交期与批量条款；设备维修人员关心适配设备、安装条件与替代关系。现象是很多官网只放一张产品目录 PDF，原因是把参数交给附件处理；影响是买家无法确认适配，询盘里反复追问基础信息。判断是：定位阶段就把“查型号—核参数—提交需求”设为主线，公司介绍退到辅助层。极站做快速建站时，通常先确认两类受众的分岔，再安排栏目。</p>
<h3>二、框架结构：产品页与资料页分开承载</h3><p>稳定层包含供应范围、资质说明、质量流程与合作方式，更新层包含产品型号、库存状态、替代型号与技术资料。每个型号独立成页，写明原厂编号、适配设备、主要参数、材质与包装信息；资料页承载可公开的说明书与检测文件索引，避免把整本手册塞进首页。两层分开后，新增型号只需复制模板并填写字段，官网当天上线后的日常维护才有秩序。</p>
<h3>三、风格配色：让参数表先读得清</h3><p>工业品页面宜采用浅底深字，主色用于控制按钮与栏目提示，强调色不宜大面积铺开。参数表在桌面端用表格呈现，移动端改为键值对列表，避免横向滚动；产品图与铭牌图完整显示，不裁切型号刻印。可读性与信息密度之间的平衡，比视觉冲击力更能影响询盘意愿。《中华人民共和国电子商务法》关于信息真实准确的要求，落到页面上就是别把模糊表述当成参数。</p>
<h3>四、SEO：型号页对应明确的搜索意图</h3><p>标题采用“原厂编号＋备件类型＋适配设备”的结构，避免所有页面都堆同一个公司名。每个型号有独立地址、摘要、规范链接与面包屑，站点地图与产品分类页相互衔接，便于搜索引擎发现新增内容，也为网站快速收录提供路径。据公开资料，schema.org 提供 Product、Offer 与 BreadcrumbList 等词汇表，用于说明产品、报价与页面层级；标注与正文一致才有意义，不能把结构化数据当成关键词堆砌区。</p>
<h3>五、GEO：把适配条件写成可引用段落</h3><p>生成式引擎更倾向摘引含型号、条件与边界的陈述句。产品页可写成“某编号备件适配某系列设备，工作温度区间为某范围，替代型号需核对接口尺寸”，问答式小标题直接覆盖常见问题：是否与原厂件通用、最小起订量如何计算、是否提供检测资料。参数只写可核对内容，避免“通用性强”“品质卓越”这类无法验证的描述。</p>
<h3>六、CRO：让技术询盘门槛降到最低</h3><p>采购人员通常在核对参数后才会提交需求，因此表单应紧随产品页出现，字段只保留单位、联系人、设备型号、需求数量与备注；批量合作则单独设置入口，收集年度用量与交付要求即可。据公开资料，谷歌 Core Web Vitals 以最大内容绘制不超过2.5秒、交互到下一次绘制不超过200毫秒、累积布局偏移不超过0.1作为体验参考；静态页面与精简脚本能减少加载等待，也降低放弃询盘的概率。</p>
<h3>需要注意什么：三个常见问答</h3><p>问：替代型号能不能直接写“通用”？答：不宜作无边界表述，应列出适配设备与接口条件，并提示核对现场工况。问：检测资料要不要全部公开？答：只展示可公开核验的部分，并保留文件编号与出具主体。问：型号页越多越好吗？答：每页对应一个明确查询意图、给出可核对参数，比批量复制更有价值。</p>
<h3>趋势判断与可执行建议</h3><p>趋势判断：工业备件信息正在从分散目录转向型号页可核验，采购与维修人员都会先查证再询盘，SEO 与 GEO 的共同底座是清楚的事实。可执行建议有三条：其一，先划分采购与维修两条咨询路径；其二，为型号与资料分别建立独立页面和问答式小标题；其三，按六维度逐项核对新页面，特别是参数字段与结构化数据的一致性。极站把六维度讲解作为 AI建站 的交付项之一，让官网当天上线之后仍能持续积累可信内容。</p>''',
  outro='极站把六维度讲解作为 AI建站 的交付项之一：标准版 998 元/年、尊享版 2980 元/年、跨境极站 5980 元/站点，均按页面类型配置标题、摘要与结构化数据。官网当天上线只是起点，网站快速收录与持续更新同样重要。',
 ),
]


def sub(pat, repl, s, flags=0):
    return re.sub(pat, lambda m: repl, s, count=1, flags=flags)


def build(a):
    s = TPL.read_text(encoding='utf-8')
    s = s.replace('微信扫码咨询二维码', '微信咨询二维码').replace('微信扫码咨询', '微信联系咨询')
    url = 'https://www.gosite.com.cn/' + a['slug']
    s = s.replace(OLD_SLUG, a['slug'])
    s = s.replace(OLD_TITLE, a['title'])
    s = s.replace(OLD_DESC, a['desc'])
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

p = ROOT / 'hub.html'
s = p.read_text(encoding='utf-8')
anchor = '<div class="article-grid">'
assert anchor in s
s = s.replace(anchor, anchor + ''.join(card(a, 'hub', 'case', D) for a in ARTICLES), 1)
p.write_text(s, encoding='utf-8')
print('hub.html 更新')

p = ROOT / 'news.html'
s = p.read_text(encoding='utf-8')
anchor = '<div class="pager" data-pager="news" data-per-page="3"><div class="article-grid">'
assert anchor in s
s = s.replace(anchor, anchor + ''.join(card(a, 'news', 'insight', D) for a in ARTICLES), 1)
p.write_text(s, encoding='utf-8')
print('news.html 更新')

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
