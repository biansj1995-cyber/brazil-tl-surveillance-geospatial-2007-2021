# IJID 投稿文件与 GitHub 上传说明（v1.2）

## 一、先上传 GitHub 仓库

1. 在 GitHub 新建仓库，建议仓库名：`brazil-tl-surveillance-geospatial-2007-2021`。
2. 不要勾选自动创建 README、license 或 .gitignore，因为压缩包内已经包含这些文件。
3. 解压 `brazil-tl-surveillance-geospatial-2007-2021_github_ready_v1_0_1_FINAL_2026-06-29.zip`。
4. 将解压出的 `brazil-tl-surveillance-geospatial-2007-2021/` 文件夹内容上传到该仓库。
5. 上传完成后，将仓库设为 Public。
6. 建议创建 release/tag：`v1.0.1`，标题可写：`Submission-ready reproducibility package`。
7. 投稿前打开仓库链接，确认 README、04_reproduction_data、05_scripts、figures、supplementary_materials、docs、checksums_sha256.txt 均可访问。

命令行方式示例：

```bash
unzip brazil-tl-surveillance-geospatial-2007-2021_github_ready_v1_0_1_FINAL_2026-06-29.zip
cd brazil-tl-surveillance-geospatial-2007-2021
git init
git branch -M main
git add .
git commit -m "Submission-ready reproducibility package v1.0.1"
git remote add origin https://github.com/biansj1995-cyber/brazil-tl-surveillance-geospatial-2007-2021.git
git push -u origin main
git tag v1.0.1
git push origin v1.0.1
```

## 二、IJID/Editorial Manager 上传建议

- Manuscript：`Final_manuscript_IJID_ready_v1_2.docx`
- Cover Letter：`Cover_letter_IJID_ready_v1_2.docx`
- Highlights：`Highlights_IJID_ready_v1_2.docx`
- Table source files：`Table_1_Data_sources_and_analytic_roles_IJID_source.docx` 和 `Table_2_Strong_historical_baseline_model_performance_IJID_source.docx`
- Figure/artwork：优先上传 artwork 文件夹中的 PDF；若系统要求位图，改传对应 TIFF。
- Supplementary material：`Supporting_Information_IJID_ready_v1_2.docx` 和 `Supplementary_Tables_S1_to_S5_IJID_ready_v1_0_0.xlsx`
- Declaration of competing interest：`Declaration_of_competing_interest_IJID_template_checked.docx`
- Reviewer suggestions：系统字段内填写 3 名真实审稿人；也可参考 `Reviewer_suggestions_IJID_template_to_complete.docx`
- Optional：若系统要求 reporting checklist，可上传 `STROBE_RECORD_reporting_note_optional.docx`，或根据编辑要求补充正式 STROBE/RECORD checklist。

## 三、投稿前最后确认

- GitHub 仓库必须已经公开，否则 manuscript 中的 Data availability 链接仍会显示不可访问。
- 若先通过 Zenodo 生成 DOI，请把 manuscript 的 Data availability 改成 GitHub + Zenodo DOI 版本后再提交。
- Reviewer suggestions 不能虚构，需要作者填入真实、无利益冲突、愿意审稿的专家信息。
