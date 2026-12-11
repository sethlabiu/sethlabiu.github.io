# 网站基础框架

已搭建基础结构，并填入 `Website Content.xlsx` 中可用的内容；视觉设计后续逐步完善。修改目标为 `sethlabiu`，原始模板目录 `sethlab` 保持不变。

## 主页面

| 页面 | 路径 | 源文件 |
| --- | --- | --- |
| Home | `/` | `_pages/about.md` |
| Publications | `/publications/` | `_pages/publications.html` |
| Projects | `/projects/` | `_pages/projects.html` |
| Team | `/team/` | `_pages/team.html` |

页头左侧显示实验室 logo、SETH Lab 名称和副标题，右侧为导航；名称和副标题分别在 `_config.yml` 的 `title`、`tagline` 中维护。页头没有底部分隔线，当前页以加粗文字标识；小于 960 像素时使用原生可展开的 Menu。链接在 `_data/navigation.yml` 中配置，导航模板在 `_includes/lab/masthead.html` 中维护，页脚模板为 `_includes/footer.html`。实验室 logo 位于 `images/lab-logo.png`，页头中桌面按 64 像素、手机按 44 像素宽度等比显示，并用作浏览器标签页图标。

四页共用 `_layouts/lab.html`，没有个人侧栏，也不会保留侧栏占用的空白。样式集中在 `_sass/layout/_lab.scss`，由 `assets/css/main.scss` 导入。页脚改为正常文档流，避免覆盖长页面。

正文沿用原模板的默认字体、颜色和标题样式；页头实验室名称单独使用 1.75rem 字号（手机 1.375rem），副标题使用 0.875rem。桌面导航文字的下端与副标题行的下端对齐。无侧栏、方形头像与响应式排列保留。浅色/深色切换由 `assets/js/lab.js` 提供，不依赖外部脚本；现有 Jekyll 部署流程保留。404 是系统页面，不计入四个主页面。

## 首页

首页在共用页头下方预留 4:1 横幅图片区域，不再重复显示实验室名称和副标题；仍保留辅助技术可读的一级标题。当前显示普通占位框；有图片后，在 `_pages/about.md` 的 `banner_image` 中填写站内路径或完整 URL，并填写 `banner_alt`。设置图片后自动替换占位框，不影响正文的模板字体和字号。

首页采用普通标题和介绍段落，包含 Research、Selected Publications；合作高校直接放在研究介绍中。研究介绍直接修改 `_pages/about.md`。Research 与 Selected Publications 之间固定显示 News 区块，从 `_data/news.yml` 按日期倒序显示最新五条：

```yaml
- date: 2026-12-02
  text: "A short lab announcement."
```

没有新闻时使用 `[]`，News 区块保留，并显示一行待更新提示。首页展示最多三篇带 `selected: true` 的论文，没有条目时显示简短提示。

## 论文

在 `_publications/` 新建 Markdown 文件，页面会按年份倒序分组。当前内容源只提供年份，因此使用 `year`，不补造具体发表日期。以下为格式示例，不代表真实论文：

```markdown
---
title: "Paper title"
year: 2026
authors: "First Author, Second Author"
venue: "Conference or journal"
excerpt: "A short summary."
selected: true
doi: "10.1234/example"
paperurl: /files/paper.pdf
codeurl: https://github.com/OWNER/REPOSITORY
projecturl: /projects/example/
---

Optional publication details in Markdown.
```

`year` 用于排序和年份分组，请始终填写。论文条目只作为数据使用，不生成站内详情页。首页 Selected Publications 和 Publications 页面中的标题直接链接到 DOI 页面；没有 DOI 时显示普通标题文字。`doi` 支持 DOI 编号或完整 DOI URL，也兼容已有 `paperurl` 中的 doi.org 链接。PDF、代码和关联项目的资源链接可以省略，资源文件放在 `files/`。

## 项目

在 `_projects/` 新建 Markdown 文件。项目页依次上下排列 Ongoing Projects 和 Completed Projects 两个区块；每个项目只显示缩略图和标题，点击进入详情页，不显示简介。各区块内部按标题排序：

```markdown
---
title: "Project title"
status: "Active"
excerpt: "A short project introduction."
image: /images/projects/example.jpg
image_alt: "Description of the project image"
---

Project details in Markdown.
```

例如 `_projects/example.md` 会生成 `/projects/example/`。图片字段支持站内路径和完整外部 URL；未提供图片时，使用通用占位图，所有项目始终保留一个 16:9 图片位置（桌面 240 × 135 像素，手机 160 × 90 像素）。

`status: Complete` 进入 Completed Projects；`status: On Hold` 的项目不显示在列表中；其余项目放入 Ongoing Projects。缺少状态时显示 Status to be confirmed，不把条目标为 Active。`status` 同时用于详情页的状态说明，详情正文及简介数据保留。

## 成员

编辑 `_data/team.yml`，用真实资料替换占位成员：

```yaml
- name: "Member name"
  role: "PhD Student"
  group: "PhD Students"
  avatar: /images/team/member.jpg
  website: https://example.com
  email: member@example.com
  bio: "Optional short biography."
```

Team 页顶部为 Work with us! 联系说明，所有现有成员统一放在 Current Members 网格中，按数据文件中的顺序显示，不再按 PI、PhD、Master 分组。身份直接使用 `role` 字段，在姓名和邮箱下方以灰色小字显示；`group: Alumni` 的成员另以校友文字名单展示。

当前成员照片为 180 × 180 像素的正方形头像，使用 `object-fit: cover` 居中裁切，桌面四列、平板两列，窄于 440 像素的手机单列。照片下依次显示普通字重的姓名、邮箱、职位；姓名限制在与头像相同的 180 像素宽度内，超出自动换行。姓名和照片链接到个人主页。导师的身份显示为 Assistant Professor。未填头像时使用通用 SVG 占位图。

成员照片放在 `images/team/`，在 `_data/team.yml` 的 `avatar` 字段填写对应路径，注意文件名大小写。已按文件名匹配 Ekaterina、Ying、Shreya、Ruby、Clara 和 Negin 的照片；其余成员保留占位图。

成员简介仍完整保存在 `_data/team.yml`，Team 页按参考布局不展示长简介，也没有 Read bio 折叠项。校友仅以文字列表展示；没有毕业年份或去向时不补造。

相册数据位于 `_data/team_photos.yml`；填写真实的 `image`、`title`、可选 `caption` 与 `url` 后显示 Photo Archives，当前为空时不显示相册区块。

Team 页正文最大宽度为 1024 像素，边距与成员网格参考 BEAR Lab；其他页面的布局不受影响。

## 旧模板示例

原有示例页面、论文、博客、报告、教学和作品条目保存在 `_drafts/template-examples/`，默认构建不会发布它们。需要参考语法时可以查看这些文件。

## 本地预览

使用兼容的 Ruby 环境、Bundler 与 Node.js，在项目根目录执行：

```bash
bundle install
npm install
npm run build:js
bundle exec jekyll serve
```

修改 `_config.yml` 后需要重启 Jekyll。当前 GitHub Actions 使用 Ruby 3.1 构建，所有站内导航使用配置的站点路径。
