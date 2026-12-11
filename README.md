# sethlabiu 网站

网站目标地址：<https://sethlabiu.github.io/>。基于 Academic Pages 模板，使用 GitHub Actions 构建和发布。

## 首次部署

1. 用有仓库管理权限的账号打开 `sethlabiu/sethlabiu` 的 **Settings → General → Repository name**，将仓库名改为 **`sethlabiu.github.io`**。本地文件夹可以继续叫 `sethlabiu`。
2. 在本地 `sethlabiu` 文件夹中更新远程地址：

   ```bash
   git remote set-url origin https://github.com/sethlabiu/sethlabiu.github.io.git
   ```

3. 将本地模板文件提交并推送到 `main`：

   ```bash
   git add .
   git commit -m "Set up Academic Pages website"
   git push -u origin main
   ```

4. 在仓库 **Settings → Pages → Build and deployment → Source** 选择 **GitHub Actions**，不用再添加工作流模板。
5. 如果首次部署在启用 Pages 前已失败，在 **Actions → Deploy Academic Pages template site to Pages** 中重新运行，或用 **Run workflow** 手动触发。部署成功后访问上方网站地址。

## 已配置的部署参数

- `_config.yml`：`url: https://sethlabiu.github.io`、`baseurl: ""`、`repository: sethlabiu/sethlabiu.github.io`。
- `.github/workflows/jekyll.yml`：推送到 `main` 时自动构建和部署。
- 保留原模板的 MIT 许可证；未复制上游仓库的 issue/PR 管理和 talkmap 自动抓取工作流。

## 后续内容编辑

已搭建 Home、Publications、Projects、Team 四个主页面，顶部导航均可访问。四页共用无侧栏布局，团队头像为圆形。已根据 `Website Content.xlsx` 填入首页介绍、10 个项目、4 篇论文和 25 位成员，头像暂用占位图。

维护方式与内容示例见 [网站结构说明](docs/site-structure.md)。旧模板页面和示例条目已归档到 `_drafts/template-examples/`，默认不参与网站构建。

- `_config.yml`：网站名称、简介和部署地址。
- `_pages/about.md`：首页内容。
- `_data/navigation.yml`：顶部导航。
- `_publications/`、`_projects/`：论文和项目 Markdown 条目。
- `_data/team.yml`、`_data/news.yml`：成员资料和首页新闻。
- `_sass/layout/_lab.scss`：四页的布局与圆形头像样式。
- `images/`、`files/`：头像、图片和附件。

本地预览需要与部署兼容的 Ruby 环境（工作流使用 Ruby 3.1），以及 Bundler 和 Node.js。安装依赖后，用 `npm run build:js` 构建脚本，再运行 `bundle exec jekyll serve`。

---

# Academic Pages
**Academic Pages is a GitHub Pages template for personal and professional portfolio-oriented websites.**

![Academic Pages template example](images/themes/homepage-light.png "Academic Pages template example")

# Getting Started

1. Register a GitHub account if you don't have one and confirm your e-mail (required!)
1. Click the "Use this template" button in the top right.
1. On the "New repository" page, enter your public repository name as "[your GitHub username].github.io", which will also be your website's URL.
1. Edit site-wide configuration in `_config.yml` and double check that the `url` is the one that you just selected in the previous step and that `repository` reflects the correct path for your repository.
1. Add your site content, upload any files (like PDFs, .zip files, etc.) to the `files/` directory. They will appear at https://[your GitHub username].github.io/files/example.pdf.
1. Check status by going to the repository settings, under: Settings -> Pages -> Source: GitHub Actions
1. (Optional) Use the Jupyter notebooks or python scripts in the `markdown_generator` folder to generate markdown files for publications and talks from a TSV file.

See more info at https://academicpages.github.io/

### Additional Tutorials

Additional tutorials for working with the Academic Pages template can be found at the following sites:
- https://jayrobwilliams.com/posts/2020/06/academic-website/

## Running locally

When you are initially working on your website, it is very useful to be able to preview the changes locally before pushing them to GitHub. To work locally you will need to:

1. Clone the repository and made updates as detailed above.

### Using a different IDE
1. Make sure you have ruby-dev, bundler, and nodejs installed
    
    On most Linux distributions and [Windows Subsystem Linux](https://learn.microsoft.com/en-us/windows/wsl/about) the command is:
    ```bash
    sudo apt install ruby-dev ruby-bundler nodejs
    ```
    If you see error `Unable to locate package ruby-bundler`, `Unable to locate package nodejs `, run the following:
    ```bash
    sudo apt update && sudo apt upgrade -y
    ```
    then try running `sudo apt install ruby-dev ruby-bundler nodejs` again.

    On MacOS the commands are:
    ```bash
    brew install ruby
    brew install node
    gem install bundler
    ```
1. Run `bundle install` to install ruby dependencies. If you get errors, delete Gemfile.lock and try again.

    If you see file permission error like `Fetching bundler-2.6.3.gem ERROR:  While executing gem (Gem::FilePermissionError) You don't have write permissions for the /var/lib/gems/3.2.0 directory.` or `Bundler::PermissionError: There was an error while trying to write to /usr/local/bin.`
    Install Gems Locally (Recommended):
    ```bash
    bundle config set --local path 'vendor/bundle'
    ```
    then try run `bundle install` again. If succeeded, you should see a folder called `vendor` and `.bundle`.

1. Run `npm run build` to generate the minimized version of the JavaScript files used by the template. This command will create the file `assets/js/main.min.js`, which is excluded from the repository in favor of building the minimized JavaScript on GitHub as part of the deployment process.

1. Run `jekyll serve -l -H localhost` to generate the HTML and serve it from `localhost:4000` the local server will automatically rebuild and refresh the pages on change to Markdown (*.md) and HTML files, while changes to the core template and configuration (i.e., `_config.yml`) will require stopping and restarting Jekyll.
    You may also try `bundle exec jekyll serve -l -H localhost` to ensure jekyll to use specific dependencies on your own local machine.

If you are running on Linux it may be necessary to install some additional dependencies prior to being able to run locally: `sudo apt install build-essential gcc make`

## Using Docker

Working from a different OS, or just want to avoid installing dependencies? You can use the provided `Dockerfile` to build a container that will run the site for you if you have [Docker](https://www.docker.com/) installed.

You can build and execute the container by running the following command in the repository:

```bash
chmod -R 777 .
docker compose up
```

You should now be able to access the website from `localhost:4000`.

### Using the DevContainer in VS Code

If you are using [Visual Studio Code](https://code.visualstudio.com/) you can use the [Dev Container](https://code.visualstudio.com/docs/devcontainers/containers) that comes with this Repository. Normally VS Code detects that a development container configuration is available and asks you if you want to use the container. If this doesn't happen you can manually start the container by **F1->DevContainer: Reopen in Container**. This restarts your VS Code in the container and automatically hosts your academic page locally on http://localhost:4000. All changes will be updated live to that page after a few seconds.

# Maintenance

Bug reports and feature requests to the template should be [submitted via GitHub](https://github.com/academicpages/academicpages.github.io/issues/new/choose). For questions concerning how to style the template, please feel free to start a [new discussion on GitHub](https://github.com/academicpages/academicpages.github.io/discussions).

This repository was forked (then detached) by [Stuart Geiger](https://github.com/staeiou) from the [Minimal Mistakes Jekyll Theme](https://mmistakes.github.io/minimal-mistakes/), which is © 2016 Michael Rose and released under the MIT License (see LICENSE.md). It is currently being maintained by [Robert Zupko](https://github.com/rjzupkoii), and additional maintainers would be welcome.

## Bugfixes and enhancements

If you have bugfixes and enhancements that you would like to submit as a pull request, you will need to [fork](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/fork-a-repo) this repository as opposed to using it as a template. This will also allow you to [synchronize your copy](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/syncing-a-fork) of the template to your fork as well.

Unfortunately, one logistical issue with a template theme like Academic Pages that makes it a little tricky to get bug fixes and updates to the core theme. If you use this template and customize it, you will probably get merge conflicts if you attempt to synchronize, although [rebasing](https://git-scm.com/docs/git-rebase) the changes from this template will work along with manually [cherry picking](https://git-scm.com/docs/git-cherry-pick) the relevant commits. If you are not comfortable with the Git command line, you can save your various `.yml` configuration files and Markdown files, delete the repository, and fork it again. 

---
<div align="center">
    
![pages-build-deployment](https://github.com/academicpages/academicpages.github.io/actions/workflows/pages/pages-build-deployment/badge.svg)
[![GitHub contributors](https://img.shields.io/github/contributors/academicpages/academicpages.github.io.svg)](https://github.com/academicpages/academicpages.github.io/graphs/contributors)
[![GitHub release](https://img.shields.io/github/v/release/academicpages/academicpages.github.io)](https://github.com/academicpages/academicpages.github.io/releases/latest)
[![GitHub license](https://img.shields.io/github/license/academicpages/academicpages.github.io?color=blue)](https://github.com/academicpages/academicpages.github.io/blob/master/LICENSE)

[![GitHub stars](https://img.shields.io/github/stars/academicpages/academicpages.github.io)](https://github.com/academicpages/academicpages.github.io)
[![GitHub forks](https://img.shields.io/github/forks/academicpages/academicpages.github.io)](https://github.com/academicpages/academicpages.github.io/fork)
</div>
