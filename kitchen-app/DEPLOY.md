# Shara's Kitchen —— 发布与跨电脑使用
### （中文说明，括号里是软件上的英文按钮名。）

网站已经发布在 GitHub Pages：
- 网站：**https://shara1206.github.io/shara-kitchen/**
- Kitchen App：**https://shara1206.github.io/shara-kitchen/kitchen-app/**

GitHub 上的 `main` 分支一更新，网站约 1 分钟后自动更新。编辑规则在根目录的 `CLAUDE.md`（§7 版本管理）。

---

## 东西放在哪

| 东西 | 放在哪 | 说明 |
|---|---|---|
| 网页、压缩后的图、脚本、`CLAUDE.md` | GitHub：`github.com/shara1206/shara-kitchen`（`main`） | **唯一正本**，网站从这里发布 |
| 贴纸原图、照片原图 | Google Drive：`My Drive/Photo/手帐素材/` | 原图库，**不进 git**（repo 是公开的，原图太大） |
| 每台电脑上的 `shara-kitchen` 文件夹 | Windows：`D:\Github\Food\shara-kitchen`<br>Mac：`~/GitHub/shara-kitchen` | 工作副本，删了随时可以重新 Clone |

不要把 `shara-kitchen` 放进任何同步盘（Google Drive、OneDrive、Dropbox，或 Mac 上开了 iCloud 同步的"文稿 / 桌面"）。
同步盘会和 git 抢着改 `.git` 里的文件，可能把仓库弄坏。

---

## 新电脑第一次设置（约 10 分钟）

1. **装 GitHub Desktop**：打开 https://desktop.github.com → **Download** → 安装 → **Sign in to GitHub.com**，
   用 `shara1206` 账号登录。名字 / 邮箱一路 **Continue / Finish**。
2. **把网站下载到这台电脑**：顶部菜单 **File → Clone repository**（克隆仓库）→ **GitHub.com** 标签 →
   选 `shara1206/shara-kitchen` → **Local path** 选上面表格里的位置 → **Clone**。
3. **装 Python 3**（跑检查脚本用）。Windows 上命令是 `python`，Mac 上是 `python3`。
   需要两个额外的包，在终端里各装一次：
   ```bash
   pip3 install pillow      # 贴纸脚本 make_stickers.py 要用（Windows：pip install pillow）
   pip3 install pypinyin    # menu.html 拼音搜索 assets/menu_pinyin.py 要用
   ```
   `check.py` 和 `kitchen-app/build-index.py` 不需要额外的包。
4. **装 Google Drive for desktop** 并登录（要处理贴纸原图的电脑才需要）。
   贴纸脚本会自己找到 Drive 里的 `menu-stickers` 文件夹，Windows 和 Mac 都一样。

---

## 每次改动：两种方式

### A. 让 Claude 在云端改（任何设备都行，手机也可以）
1. 跟 Claude 说要改什么。新页面的图片由 Shara 提供（见下面"图片"）。
2. Claude 改好，跑 `check.py`（0 errors）和 `build-index.py`，推一个**分支**，开一个 **Pull request**。
3. 你在 github.com 打开这个仓库 → **Pull requests** 标签 → 点进去 → 绿色 **Merge pull request** → **Confirm merge**。
4. 约 1 分钟后网站更新。
5. 合并以后，每台电脑上的副本都比 GitHub 旧了 —— 下次在哪台电脑开工，先 Pull（见 B 的第 1 步）。

合错了也不要紧：Pull request 页面上有 **Revert** 按钮，一键撤销。

### B. 在电脑上改（你自己改，或者本机的 Claude 改）
GitHub Desktop 顶栏最右边的按钮会变：

| 按钮显示 | 意思 | 做什么 |
|---|---|---|
| **Fetch origin** | 不确定 GitHub 上有没有新东西 | 点一下，只是去查，不改文件 |
| **Pull origin ↓N** | GitHub 上有 N 个新提交 | 点它，下载到这台电脑 |
| **Push origin ↑N** | 这台电脑有 N 个提交还没传 | 点它，传到 GitHub |
| **Fetch origin**（没有数字） | 两边一致 | 可以开工 / 可以关电脑 |

1. **开工**：确认左上角是 `shara-kitchen`、分支是 `main` → 点 **Fetch origin** → 变成 **Pull origin** 就点 →
   按钮变回没有数字的 Fetch origin，再开始改。
2. **改**：按 `CLAUDE.md` 的规则改。新增或挪动页面后要重建 app 数据：
   `cd kitchen-app && python3 build-index.py`
3. **检查**：`python3 check.py` → 必须 **0 errors**。
4. **收工**：左边 **Changes** 列出改过的文件 → 左下角 **Summary** 写一句改了什么 → **Commit to main** →
   按钮变成 **Push origin ↑1** → 点它 → 变回没有数字的 Fetch origin 才算收工。

快捷键：Pull = Shift+Command+P（Windows：Ctrl+Shift+P），Push = Command+P（Windows：Ctrl+P）。

### 两条铁律
1. **开工先 Pull，收工一定 Push。** 一台电脑上留着没推的改动，换到别的电脑就看不到 —— 还会和别处的改动冲突。
2. **同一页同一时间只在一个地方改。** Claude 开着还没 Merge 的 Pull request，就先别在电脑上改同一页。

---

## 图片

新页面的图由 Shara 提供。**原图只存 Google Drive，repo 只收压缩好的版本。**

| 图 | 原图放哪 | 网站用的版本 |
|---|---|---|
| 贴纸（插画） | `My Drive/Photo/手帐素材/menu-stickers/<分类>/NNN-菜名.png`，并在同一文件夹的 `菜名与文件对照表.csv` 加一行 | `assets/stickers/sm/NNN.webp`（菜单）+ `lg/NNN.webp`（有菜谱页才要） |
| 成品 / 步骤照片 | `My Drive/Photo/手帐素材/recipe-photos/<页面名>/` | `<页面所在文件夹>/images/<页面名>/Final.jpg`，约 800px 宽、约 100 KB 的 JPEG |

**做贴纸**（在装了 Drive 的电脑上，或者交给 Claude）：
```bash
python3 assets/stickers/make_stickers.py --only 236 --lg 236   # 新菜，有菜谱页
python3 assets/stickers/make_stickers.py --only 236            # 新菜，只上菜单
```
然后在 `assets/stickers/index.csv` 加一行（脚本会提醒）。日常一定加 `--only`：不加就会重做全部约 235 张，
Mac 上要先从 Drive 下载约 420 MB 原图。

---

## 手机上装 App

- **安卓（Chrome）**：打开 App 地址 → 右上角 **⋮** → **添加到主屏幕 / 安装应用**。
- **iPhone / iPad（Safari）**：打开 App 地址 → 底部 **分享** 按钮 → **添加到主屏幕**。

装好后趁有网打开几个菜谱，之后没网也能看。网站更新后，App 下次打开会自动拿到新内容。

---

## 遇到问题

- **Push 被拒绝（rejected / fetch first）** → GitHub 上有你这台电脑没有的新提交。先点 **Pull origin**，再 **Push**。
- **Pull 时弹出冲突（conflict）** → 你和别处改了同一个文件的同一段。别乱点，截图发给 Claude。
- **网站显示 404 或没更新** → 等 1–2 分钟再刷新；在仓库 **Settings → Pages** 确认 Source 是 **Deploy from a branch**、
  Branch 是 **main**、文件夹是 **/ (root)**。
- **贴纸脚本说找不到 Drive 文件夹** → 确认 Google Drive for desktop 开着并已登录；还不行就把文件夹路径作为第一个参数传进去。
- **Chrome / Safari 没有"安装 / 添加到主屏幕"** → 确认打开的是 `https://shara1206.github.io/…`，不是电脑上的文件。
- **心愿单** 的密码只在 Apps Script 的脚本属性 `WISH_PASSWORD` 里，不在网页、不在 repo —— repo 是公开的，任何密码都不要写进来。
