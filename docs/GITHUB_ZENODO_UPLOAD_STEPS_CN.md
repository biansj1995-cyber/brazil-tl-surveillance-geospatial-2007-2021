# GitHub / Zenodo 上传步骤

推荐仓库名称：`brazil-tl-surveillance-geospatial-2007-2021`  
推荐 GitHub URL：`https://github.com/biansj1995-cyber/brazil-tl-surveillance-geospatial-2007-2021`  
推荐 release tag：`v1.0.0`

## 1. 先创建 private repository

1. 登录 GitHub。
2. 点击 **New repository**。
3. Repository name 填：`brazil-tl-surveillance-geospatial-2007-2021`。
4. Visibility 先选 **Private**。
5. 不要勾选初始化 README / license，因为本包已经包含这些文件。

## 2. 上传本 repository 文件夹

推荐使用 GitHub Desktop 或命令行，不建议网页拖拽，因为 derived data 文件较大。

命令行示例：

```bash
git clone https://github.com/biansj1995-cyber/brazil-tl-surveillance-geospatial-2007-2021.git
cd brazil-tl-surveillance-geospatial-2007-2021
# 将本包内所有文件复制到这个文件夹
git add .
git commit -m "Initial reproducibility release for Brazilian TL analysis"
git push origin main
```

## 3. 投稿当天公开并创建 release

1. 在 GitHub repository 的 Settings 中把 private 改为 public。
2. 点击 **Releases** -> **Draft a new release**。
3. Tag 填 `v1.0.0`。
4. Title 填 `Brazilian TL surveillance geospatial analysis, 2007-2021, v1.0.0`。
5. 发布 release。

## 4. 连接 Zenodo 生成 DOI

1. 登录 Zenodo，选择 **Log in with GitHub**。
2. 在 Zenodo 的 GitHub integration 页面打开本 repository 的开关。
3. GitHub release 发布后，Zenodo 会自动归档并生成 DOI。
4. 将 DOI 填入 manuscript 的 Data availability statement。

## 5. 投稿文件中替换 Data availability

见 `docs/DATA_AVAILABILITY_TEXT_TO_INSERT_AFTER_ZENODO.md`。
