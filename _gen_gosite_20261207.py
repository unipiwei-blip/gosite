# -*- coding: utf-8 -*-
"""2026-12-07 极站两篇六维度案例讲解文章，更新 hub/news/sitemap/llms。"""
from pathlib import Path
import re, json

ROOT = Path(__file__).resolve().parent
TPL = ROOT / 'article-law-firm-case-20261204.html'
D = '2026-12-07'
OLD_SLUG = 'article-law-firm-case-20261204.html'
OLD_TITLE = '法诚律师团队官网六维度案例讲解：AI建站把专业分享做成可信入口'
OLD_DESC = '以法诚律师团队官网为样本，按构思定位、框架结构、风格配色、SEO、GEO、CRO 六维度拆解专业服务官网的内容分层与询盘路径。'
OLD_KEYS = '极站 · AI 建站,极站,AI建站,快速建站,官网当天上线,网站快速收录,SEO-GEO优化,案例讲解,法诚律师团队'

ARTICLES = [
dict(
  slug='article-medical-device-distributor-case-20261207.html',
  title='医疗器械经销官网六维度案例讲解：AI建站把资质与产品资料做成可信入口',
  desc='以一家区域医疗器械经销机构的官网需求为样本，按构思定位、框架结构、风格配色、SEO、GEO、CRO 六维度拆解资质展示、产品资料与咨询路径。',
  keywords='极站,AI建站,快速建站,官网当天上线,网站快速收录,SEO-GEO优化,医疗器械经销官网,六维度案例',
  cover='cover-static-seo.png', cover_alt='医疗器械经销官网六维度案例封面',
  lead='据公开资料，《医疗器械监督管理条例》修订后自2021年6月1日起施行，《医疗器械网络销售监督管理办法》自2018年3月1日起施行，《互联网广告管理办法》自2023年5月1日起施行。医疗器械经销官网首先要回答资质是否可查、产品资料是否完整，再谈咨询。极站（极站 · AI 建站）以一家区域经销机构的官网需求为样本，按构思定位、框架结构、风格配色、SEO、GEO、CRO 六个维度拆解可信入口的搭建方法。',
  notice='医疗器械经销官网的价值在可核验：资质、适用范围与咨询边界写清楚，信任才有着落。',
  body='''<h3>一、构思定位：先把采购与使用者的问题分开</h3><p>医疗器械经销官网的访客大致分三类：医疗机构采购人员关心资质、供货范围、型号与售后流程；科室使用者关心产品说明与适用场景；合作方关心服务能力与区域覆盖。现象是许多官网把三类问题压进一张产品海报，原因是把官网当成宣传册；影响是采购人员找不到资质编号，使用者看不到完整说明。判断是：定位阶段就把“查资质—看产品—问供给”设为主线。极站做快速建站时，通常先画意图清单，再决定页面顺序。</p>
<h3>二、框架结构：资质页与产品页分开承载</h3><p>稳定层包含企业介绍、经营资质、服务流程与售后政策，更新层包含产品目录、型号参数与资料下载。资质页逐项列明可公开的许可与备案信息，附查询路径说明；产品页按品类与适用场景分组，每款产品写明型号、注册证编号或与正文一致的公开信息，避免把适用范围写成疗效承诺。两层分开后，新增产品只需复用模板，官网当天上线后的维护才有秩序。</p>
<h3>三、风格配色：让编号与说明先读得清</h3><p>医疗相关页面宜使用克制配色与较高对比度文字，避免大面积红绿暗示。资质编号、型号参数与适用范围应在首屏可读，移动端把表格改为键值对列表；产品图与包装标识完整显示，不能因为版面需要裁掉标签与编号。据公开资料，《互联网广告管理办法》自2023年5月1日起施行，医疗、药品、医疗器械广告需依法审查；页面表达保持客观，比夸张视觉更符合访问者的核对习惯。</p>
<h3>四、SEO：资质与产品各自对应明确意图</h3><p>标题采用“品类＋型号＋适用场景”的结构，避免所有页面堆同一个公司名。资质页、产品页分别配置独立摘要、规范链接与面包屑，站点地图按更新频率收录新页面，为网站快速收录提供可抓取路径。据公开资料，schema.org 提供 Organization、Product 与 BreadcrumbList 等词汇表，用于说明主体、产品与页面层级；标注内容必须与正文一致，不能把结构化数据当成关键词堆砌区。</p>
<h3>五、GEO：把边界条件写成可引用段落</h3><p>生成式引擎更倾向摘引含型号、条件与边界的陈述句。产品页可写成“某型号产品适用于某类场景，具体配置以注册资料与厂家说明为准”，问答式小标题直接覆盖真实问题：资质如何查询、供货范围怎样确认、售后流程如何安排。根据《医疗器械网络销售监督管理办法》的公开口径，网络销售环节需要展示相应资质信息；事实写清楚，既服务 AI 问答，也减少反复沟通。</p>
<h3>六、CRO：把咨询放在资料之后的最短路径上</h3><p>采购人员通常在看完资质与产品资料后才决定沟通，因此咨询入口应紧随产品页出现，表单字段只保留单位、联系人、联系方式与关注型号；售后问题单独设置入口，不与采购咨询混在一起。据公开资料，谷歌 Core Web Vitals 以最大内容绘制不超过2.5秒、交互到下一次绘制不超过200毫秒、累积布局偏移不超过0.1作为体验参考。页面轻、跳转少，本身就是转化设计的一部分，而不是上线后的补丁。</p>
<h3>需要注意什么：三个常见问答</h3><p>问：产品页能不能写疗效？答：不宜作无依据表述，应限于可公开的注册资料与适用范围说明。问：资质图片要不要全部展示？答：展示可公开核验的信息并提供查询路径，避免模糊截图。问：产品越多越好吗？答：每页对应一个明确查询意图、给出可核对字段，比批量复制更有价值。</p>
<h3>趋势判断与可执行建议</h3><p>趋势判断：医疗器械经销信息正在从销售话术转向资质与型号可核验，搜索与 AI 问答都更看重可核对的事实。可执行建议有三条：其一，先列采购与使用者两类意图，确定资质页与产品页归属；其二，为型号与资质分别建立独立地址和问答式小标题；其三，按六维度逐项核对新页面，尤其检查结构化数据与正文是否一致。极站把六维度讲解作为 AI建站 的交付项之一，让官网当天上线之后仍能持续积累可被找到的产品内容。</p>''',
  outro='极站把六维度讲解作为 AI建站 的交付项之一：标准版 998 元/年、尊享版 2980 元/年、跨境极站 5980 元/站点，均按页面类型配置标题、摘要与结构化数据。官网当天上线只是起点，网站快速收录与持续更新同样重要。',
 ),
 dict(
  slug='article-saas-service-case-20261207.html',
  title='SaaS软件服务商官网六维度案例讲解：极站把能力清单与交付记录做成询盘入口',
  desc='以一家面向制造企业的SaaS软件服务商官网需求为样本，按构思定位、框架结构、风格配色、SEO、GEO、CRO 六维度拆解能力清单、交付记录与询盘路径。',
  keywords='极站,AI建站,快速建站,官网当天上线,网站快速收录,SEO-GEO优化,SaaS软件官网,六维度案例',
  cover='cover-geo.png', cover_alt='SaaS软件服务商官网六维度案例封面',
  lead='据公开资料，《中华人民共和国数据安全法》自2021年9月1日起施行，《中华人民共和国个人信息保护法》自2021年11月1日起施行。企业选型软件服务时，先看功能是否对应业务，再看数据责任与交付记录是否说清。极站（极站 · AI 建站）以一家面向制造企业的SaaS软件服务商官网需求为样本，按构思定位、框架结构、风格配色、SEO、GEO、CRO 六个维度拆解可信询盘入口。',
  notice='软件官网不能只写“功能强大”：能力边界、数据责任与交付记录写清楚，询盘才有质量。',
  body='''<h3>一、构思定位：把业务方与技术方的问题分开</h3><p>SaaS软件官网的访客主要有两类：业务负责人关心场景、工时与协同效果；技术负责人关心部署方式、接口权限与数据边界。现象是许多官网只堆功能名词，原因是把产品清单当成答案；影响是业务方看不懂、技术方不敢决策。判断是：定位阶段就把“找场景—核边界—看交付—提需求”设为主线。极站做快速建站时，通常先确认两类受众的分岔，再安排栏目。</p>
<h3>二、框架结构：功能页与交付页分开承载</h3><p>稳定层包含公司介绍、产品模块、服务流程与客户支持，更新层包含版本说明、行业案例、接口文档索引与常见问题。每个功能模块独立成页，写明适用岗位、输入数据、输出结果与不覆盖范围；交付页按实施阶段列出调研、配置、培训与验收节点。两层分开后，新增模块只需复制模板并填写字段，官网当天上线后的日常维护才有秩序。</p>
<h3>三、风格配色：让能力清单先读得清</h3><p>软件产品页面宜采用浅底深字，主色用于控制按钮与栏目提示，强调色不宜大面积铺开。功能对比在桌面端用表格呈现，移动端改为键值对列表，避免横向滚动；界面截图按比例完整显示，不裁掉菜单与字段标签。《中华人民共和国数据安全法》与《中华人民共和国个人信息保护法》对数据处理提出要求，落到页面上就是不把模糊承诺当成产品能力。</p>
<h3>四、SEO：模块页对应明确的搜索意图</h3><p>标题采用“业务场景＋模块名称＋适用行业”的结构，避免所有页面都堆同一个产品名。每个模块有独立地址、摘要、规范链接与面包屑，站点地图与产品分类页相互衔接，便于搜索引擎发现新增内容，也为网站快速收录提供路径。据公开资料，schema.org 提供 SoftwareApplication、FAQPage 与 BreadcrumbList 等词汇表，用于说明软件、问答与页面层级；标注与正文一致才有意义。</p>
<h3>五、GEO：把适用条件写成可引用段落</h3><p>生成式引擎更倾向摘引含场景、条件与边界的陈述句。模块页可写成“某模块适用于多工厂库存协同，实施前提是基础数据完整，接口权限由企业方配置”，问答式小标题直接覆盖常见问题：是否支持本地部署、数据导出格式有哪些、实施周期如何估算。边界写清楚，既便于 AI 引用，也避免销售与交付口径不一致。</p>
<h3>六、CRO：让技术评估与商务沟通各走短路径</h3><p>业务方通常在看完场景说明后愿意沟通，技术方则需要先确认接口与数据边界，因此页面应提供两条入口：商务咨询只收集单位、联系人与关注模块；技术评估收集系统清单、接口需求与数据量级即可。据公开资料，谷歌 Core Web Vitals 以最大内容绘制不超过2.5秒、交互到下一次绘制不超过200毫秒、累积布局偏移不超过0.1作为体验参考；静态页面与精简脚本能减少加载等待，也降低放弃咨询的概率。</p>
<h3>需要注意什么：三个常见问答</h3><p>问：功能清单要不要写得越多越好？答：不宜堆砌，应把每个模块的输入、输出与不覆盖范围写清楚。问：客户案例如何脱敏？答：只展示可公开的行业与场景描述，避免披露对方数据。问：模块页越多越好吗？答：每页对应一个明确查询意图和可核对字段，比批量复制更有价值。</p>
<h3>趋势判断与可执行建议</h3><p>趋势判断：企业软件选型正在从功能对比转向能力边界与交付记录核验，SEO 与 GEO 的共同底座是清楚的事实。可执行建议有三条：其一，先划分业务方与技术方两条咨询路径；其二，为模块与交付节点分别建立独立页面和问答式小标题；其三，按六维度逐项核对新页面，特别是数据责任表述与结构化数据的一致性。两条咨询路径要分别配置承接人，避免技术问题被商务话术带过；页面上的每条能力边界也应能在交付文档中找到对应条款。极站把六维度讲解作为 AI建站 的交付项之一，让官网当天上线之后仍能持续积累可信内容。</p>''',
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
