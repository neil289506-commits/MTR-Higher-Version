# Minecraft-Mappings 26.2（Fabric）移植進度

- `tools/`：從 1.20.4 Forge holder jar 抽出 mapped API，對照 26.2 jar 與 1.20.4 Mojang 對照表，推論改名（`resolved.tsv` 為結果）。
- `holder-gen/`：改自原專案 generator，可直接用 javac 對著 26.2 jar 執行（不需要 Gradle/Loom）。
- `holder-src/`：自動產生的 26.2 holder（194 個類別，`javac` 編譯 0 錯誤）。

## 統計（MTR 用到的 7087 個 mapped 方法）
可直接使用或自動配對 4874、API 變動需手寫轉接 716、類別被移除/改名 92、其他 618（非 MC 委派）。

## 手寫層（`mapper-src/`）
由 1.20.4 的 mapper/registry/render/mixin（100 檔）以 `tools/port_src.py` 自動把 Yarn 名稱換成 Mojang 名稱，目前編譯錯誤約 556 個（`tools/compile-errors-latest.txt`），多數在渲染相關檔案。

## 尚未完成
- 渲染層改寫（26.2 已改用 RenderPipeline／GuiGraphicsExtractor／SubmitNodeCollector）
- Fabric API 變動（網路 payload、ItemGroup、實體 builder 等）
- Mixin 目標改為 Mojang 名稱
- MTR 主程式（370 檔）
