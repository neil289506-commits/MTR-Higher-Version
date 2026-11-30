# Minecraft-Mappings 26.2（Fabric）移植進度

- `tools/`：從 1.20.4 Forge holder jar 抽出 mapped API，對照 26.2 jar 與 1.20.4 Mojang 對照表，推論改名（`resolved.tsv` 為結果）。
- `holder-gen/`：改自原專案 generator，可直接用 javac 對著 26.2 jar 執行（不需要 Gradle/Loom）。
- `holder-src/`：自動產生的 26.2 holder（194 個類別，`javac` 編譯 0 錯誤）。

## 統計（MTR 用到的 7087 個 mapped 方法）
可直接使用或自動配對 4874、API 變動需手寫轉接 716、類別被移除/改名 92、其他 618（非 MC 委派）。

## 尚未完成
mapper / registry / render / mixin（約 100 個手寫檔）、MTR 主程式。
